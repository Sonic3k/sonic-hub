package com.sonic.angels.service;

import com.sonic.angels.model.dto.QuestDto;
import com.sonic.angels.model.entity.Quest;
import com.sonic.angels.model.entity.QuestGroup;
import com.sonic.angels.repository.QuestGroupRepository;
import com.sonic.angels.repository.QuestRepository;
import org.springframework.data.domain.Sort;
import org.springframework.jdbc.core.namedparam.MapSqlParameterSource;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.sql.ResultSet;
import java.sql.SQLException;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.ZoneOffset;
import java.time.format.DateTimeParseException;
import java.util.*;
import java.util.regex.Pattern;

/**
 * The Nhiệm vụ tab: what he has to get done, as quests with steps. A tree is read in one statement (a recursive query
 * from the tops down), so a list costs the same whatever the number of quests and steps.
 *
 * How the states move along a tree, the same for every caller (the web, and Claude writing through the API):
 * - closing a quest (DONE or DROPPED) closes the steps still open under it the same way;
 * - when the last open step of a quest closes and at least one of its steps is done, the quest is done, and so on up;
 * - opening a step again, or putting an open step under a closed quest, opens every closed quest above it.
 *
 * A write changes the entity first and flushes it; what follows (the states up and down the tree) goes through SQL
 * only, so no entity held by the session can write an old state back.
 */
@Service
@Transactional
public class QuestService {

    public static final String OPEN = "OPEN", DONE = "DONE", DROPPED = "DROPPED";
    private static final Set<String> STATES = Set.of(OPEN, DONE, DROPPED);
    /** the colours a new group takes in turn, from the 2.4 set: the tab's own gold first */
    private static final List<String> PALETTE = List.of("#8A6A0A", "#2F6B4F", "#A8385F", "#27408B", "#0F6A63", "#6B4F8F", "#B5541B", "#4D5863");
    private static final Pattern HEX = Pattern.compile("^#[0-9A-Fa-f]{6}$");
    /** a quest and every step under it, at any depth (UNION, not UNION ALL: a loop in the data could not run forever) */
    private static final String SUBTREE = "WITH RECURSIVE t AS (SELECT id FROM quests WHERE id = :id "
        + "UNION SELECT q.id FROM quests q JOIN t ON q.parent_id = t.id) ";
    private static final Comparator<QuestDto.Node> BY_ORDER = Comparator.comparingInt((QuestDto.Node n) -> n.sortOrder)
        .thenComparing(n -> n.createdAt, Comparator.nullsLast(Comparator.naturalOrder()));

    private final QuestRepository repo;
    private final QuestGroupRepository groupRepo;
    private final NamedParameterJdbcTemplate jdbc;

    public QuestService(QuestRepository repo, QuestGroupRepository groupRepo, NamedParameterJdbcTemplate jdbc) {
        this.repo = repo; this.groupRepo = groupRepo; this.jdbc = jdbc;
    }

    // ── read ────────────────────────────────────────────────────────────────

    /** The quests at the top of their trees, each with all its steps. state: open (the default) — still to do, in
     *  their order; closed — done or given up, the latest first; all. inclNote: the notes too (a list leaves them out,
     *  hasNote says there is one). One statement. */
    @Transactional(readOnly = true)
    public List<QuestDto.Node> list(String state, boolean inclNote) {
        String s = state == null || state.isBlank() ? "open" : state.trim().toLowerCase(Locale.ROOT);
        List<String> tops = switch (s) {
            case "open" -> List.of(OPEN);
            case "closed" -> List.of(DONE, DROPPED);
            case "all" -> List.of(OPEN, DONE, DROPPED);
            default -> throw new IllegalArgumentException("state is open, closed or all");
        };
        String sql = "WITH RECURSIVE t AS (" + columns(inclNote) + " WHERE q.parent_id IS NULL AND q.status IN (:tops) "
            + "UNION " + columns(inclNote) + " JOIN t ON q.parent_id = t.id) SELECT * FROM t";
        List<QuestDto.Node> roots = tree(jdbc.query(sql, new MapSqlParameterSource("tops", tops), QuestService::row));
        roots.sort(s.equals("closed")
            ? Comparator.comparing((QuestDto.Node n) -> n.doneAt, Comparator.nullsLast(Comparator.reverseOrder()))
            : BY_ORDER);
        return roots;
    }

    /** One quest (or one step), with every step under it and every note. One statement. */
    @Transactional(readOnly = true)
    public QuestDto.Node detail(UUID id) {
        String sql = "WITH RECURSIVE t AS (" + columns(true) + " WHERE q.id = :id "
            + "UNION " + columns(true) + " JOIN t ON q.parent_id = t.id) SELECT * FROM t";
        List<QuestDto.Node> tops = tree(jdbc.query(sql, new MapSqlParameterSource("id", id), QuestService::row));
        return tops.stream().filter(n -> n.id.equals(id)).findFirst()
            .orElseThrow(() -> new NoSuchElementException("Quest not found: " + id));
    }

    /** The groups, in their order. */
    @Transactional(readOnly = true)
    public List<QuestDto.Group> groups() {
        return groupRepo.findAll(Sort.by("sortOrder", "name")).stream().map(QuestService::group).toList();
    }

    // ── write: quests ───────────────────────────────────────────────────────

    /** A quest, with the steps given under it; as a step of parentId when given. An open step put under a closed
     *  quest opens it again. Answers the new quest whole. */
    public QuestDto.Node create(QuestDto.Request r) {
        Quest parent = blank(r.parentId) ? null : get(uuid(r.parentId, "parentId"));
        Quest q = build(r, parent);
        repo.flush();
        if (parent != null && OPEN.equals(q.getStatus())) reopenAbove(q.getId());
        return detail(q.getId());
    }

    /** See {@link QuestDto.Request}: a field left out keeps what is there. A change of status moves the tree as the
     *  class says. Answers the quest whole. */
    public QuestDto.Node update(UUID id, QuestDto.Request r) {
        Quest q = get(id);
        boolean moved = false;
        if (r.parentId != null) {
            Quest to = blank(r.parentId) ? null : get(uuid(r.parentId, "parentId"));
            UUID from = q.getParent() == null ? null : q.getParent().getId();
            if (!Objects.equals(from, to == null ? null : to.getId())) { move(q, to); moved = true; }
        }
        if (r.title != null) q.setTitle(title(r.title));
        if (r.note != null) q.setNote(text(r.note));
        if (r.dueOn != null) q.setDueOn(day(r.dueOn));
        if (r.sortOrder != null) q.setSortOrder(r.sortOrder);
        if (q.getParent() == null) {
            if (r.groupId != null || r.group != null) q.setGroup(group(r.groupId, r.group));
            if (r.tracked != null) q.setTracked(r.tracked);
        }
        repo.flush();
        // from here on only SQL: the entity is not touched again
        if (moved && OPEN.equals(q.getStatus())) reopenAbove(id);
        if (r.status != null) {
            String s = state(r.status);
            if (!s.equals(q.getStatus())) {
                if (OPEN.equals(s)) open(id); else close(id, s);
            }
        }
        return detail(id);
    }

    /** The quest goes, with every step under it. The quest above is done if what is left of it is. */
    public void delete(UUID id) {
        List<UUID> parent = jdbc.query("SELECT parent_id FROM quests WHERE id = :id", new MapSqlParameterSource("id", id),
            (rs, n) -> rs.getObject("parent_id", UUID.class));
        if (parent.isEmpty()) throw new NoSuchElementException("Quest not found: " + id);
        jdbc.update(SUBTREE + "DELETE FROM quests WHERE id IN (SELECT id FROM t)", new MapSqlParameterSource("id", id));
        if (parent.get(0) != null) doneAbove(parent.get(0), now());
    }

    // ── write: groups ───────────────────────────────────────────────────────

    public QuestDto.Group createGroup(QuestDto.GroupRequest r) {
        String name = groupName(r.name);
        if (groupRepo.findFirstByNameIgnoreCase(name).isPresent()) throw new IllegalArgumentException("there is already a group called " + name);
        QuestGroup g = newGroup(name);
        if (r.color != null && !r.color.isBlank()) g.setColor(color(r.color));
        if (r.sortOrder != null) g.setSortOrder(r.sortOrder);
        return group(groupRepo.saveAndFlush(g));
    }

    /** a field left out keeps what is there */
    public QuestDto.Group updateGroup(UUID id, QuestDto.GroupRequest r) {
        QuestGroup g = groupRepo.findById(id).orElseThrow(() -> new NoSuchElementException("Quest group not found: " + id));
        if (r.name != null) {
            String name = groupName(r.name);
            groupRepo.findFirstByNameIgnoreCase(name).filter(o -> !o.getId().equals(id))
                .ifPresent(o -> { throw new IllegalArgumentException("there is already a group called " + name); });
            g.setName(name);
        }
        if (r.color != null) g.setColor(r.color.isBlank() ? null : color(r.color));
        if (r.sortOrder != null) g.setSortOrder(r.sortOrder);
        return group(groupRepo.saveAndFlush(g));
    }

    /** The group goes; its quests stay, in no group. */
    public void deleteGroup(UUID id) {
        QuestGroup g = groupRepo.findById(id).orElseThrow(() -> new NoSuchElementException("Quest group not found: " + id));
        jdbc.update("UPDATE quests SET group_id = NULL WHERE group_id = :id", new MapSqlParameterSource("id", id));
        groupRepo.delete(g);
    }

    // ── the tree's states ───────────────────────────────────────────────────

    /** a quest and the steps given under it, saved top down; steps without an order take theirs as given */
    private Quest build(QuestDto.Request r, Quest parent) {
        Quest q = new Quest();
        q.setParent(parent);
        q.setTitle(title(r.title));
        q.setNote(text(r.note));
        q.setDueOn(day(r.dueOn));
        String status = r.status == null ? OPEN : state(r.status);
        q.setStatus(status);
        if (!OPEN.equals(status)) q.setDoneAt(now());
        if (parent == null) {
            q.setGroup(group(r.groupId, r.group));
            q.setTracked(Boolean.TRUE.equals(r.tracked));
        }
        q.setSortOrder(r.sortOrder != null ? r.sortOrder : nextOrder(parent));
        repo.save(q);
        if (r.steps != null) {
            int order = 0;
            for (QuestDto.Request s : r.steps) {
                if (s == null) continue;
                order = s.sortOrder != null ? s.sortOrder : order + 1;
                s.sortOrder = order;
                build(s, q);
            }
        }
        return q;
    }

    /** under another quest (a step has no group and is not tracked of its own), or to the top; it goes last there */
    private void move(Quest q, Quest to) {
        if (to != null) {
            if (subtree(q.getId()).contains(to.getId()))
                throw new IllegalArgumentException("a quest cannot go under itself or under one of its own steps");
            q.setGroup(null);
            q.setTracked(false);
        }
        q.setParent(to);
        q.setSortOrder(nextOrder(to));
    }

    /** done or given up: the steps still open under it go the same way, then the quests above may be done */
    private void close(UUID id, String status) {
        LocalDateTime at = now();
        jdbc.update(SUBTREE + "UPDATE quests SET status = :s, done_at = :at, updated_at = :at "
                + "WHERE id IN (SELECT id FROM t) AND (id = :id OR status = 'OPEN')",
            new MapSqlParameterSource("id", id).addValue("s", status).addValue("at", at));
        UUID parent = jdbc.queryForObject("SELECT parent_id FROM quests WHERE id = :id", new MapSqlParameterSource("id", id), UUID.class);
        if (parent != null) doneAbove(parent, at);
    }

    /** From a quest one of whose steps just closed, up the tree: a quest left with no open step, and at least one
     *  done, is done. The chain above is read in one statement, and the quests that are done written in one more. */
    private void doneAbove(UUID quest, LocalDateTime at) {
        // the quest and every quest above it, the nearest first, each with how many of its steps are open and done
        List<Object[]> chain = jdbc.query("WITH RECURSIVE up AS (SELECT id, parent_id, status, 0 AS depth FROM quests WHERE id = :p "
                + "UNION ALL SELECT q.id, q.parent_id, q.status, up.depth + 1 FROM quests q JOIN up ON q.id = up.parent_id WHERE up.depth < 64) "
                + "SELECT up.id, up.status, "
                + "(SELECT count(*) FROM quests c WHERE c.parent_id = up.id AND c.status = 'OPEN') AS open_steps, "
                + "(SELECT count(*) FROM quests c WHERE c.parent_id = up.id AND c.status = 'DONE') AS done_steps "
                + "FROM up ORDER BY up.depth", new MapSqlParameterSource("p", quest),
            (rs, n) -> new Object[]{ rs.getObject("id", UUID.class), rs.getString("status"), rs.getLong("open_steps"), rs.getLong("done_steps") });
        List<UUID> done = new ArrayList<>();
        for (Object[] q : chain) {
            // above the first, the quest just below was open when read and is done now
            long below = done.isEmpty() ? 0 : 1, open = (long) q[2] - below, closed = (long) q[3] + below;
            if (!OPEN.equals(q[1]) || open > 0 || closed == 0) break;
            done.add((UUID) q[0]);
        }
        if (!done.isEmpty())
            jdbc.update("UPDATE quests SET status = 'DONE', done_at = :at, updated_at = :at WHERE id IN (:ids)",
                new MapSqlParameterSource("ids", done).addValue("at", at));
    }

    /** open again, and so is every closed quest above it */
    private void open(UUID id) {
        jdbc.update("UPDATE quests SET status = 'OPEN', done_at = NULL, updated_at = :at WHERE id = :id",
            new MapSqlParameterSource("id", id).addValue("at", now()));
        reopenAbove(id);
    }

    /** every closed quest above this one opens again */
    private void reopenAbove(UUID id) {
        jdbc.update("WITH RECURSIVE up AS (SELECT parent_id AS id FROM quests WHERE id = :id AND parent_id IS NOT NULL "
                + "UNION SELECT q.parent_id FROM quests q JOIN up ON q.id = up.id WHERE q.parent_id IS NOT NULL) "
                + "UPDATE quests SET status = 'OPEN', done_at = NULL, updated_at = :at WHERE id IN (SELECT id FROM up) AND status <> 'OPEN'",
            new MapSqlParameterSource("id", id).addValue("at", now()));
    }

    private Set<UUID> subtree(UUID id) {
        return new HashSet<>(jdbc.query(SUBTREE + "SELECT id FROM t", new MapSqlParameterSource("id", id), (rs, n) -> rs.getObject("id", UUID.class)));
    }

    /** after the ones already there: under a quest, or at the top */
    private int nextOrder(Quest parent) {
        Integer max = parent == null
            ? jdbc.queryForObject("SELECT MAX(sort_order) FROM quests WHERE parent_id IS NULL", new MapSqlParameterSource(), Integer.class)
            : jdbc.queryForObject("SELECT MAX(sort_order) FROM quests WHERE parent_id = :p", new MapSqlParameterSource("p", parent.getId()), Integer.class);
        return max == null ? 1 : max + 1;
    }

    // ── groups ──────────────────────────────────────────────────────────────

    /** groupId ("" for none) first; else group, a name found whatever the case or made; neither: none */
    private QuestGroup group(String groupId, String groupName) {
        if (groupId != null) return blank(groupId) ? null
            : groupRepo.findById(uuid(groupId, "groupId")).orElseThrow(() -> new IllegalArgumentException("Quest group not found: " + groupId));
        if (blank(groupName)) return null;
        String name = groupName(groupName);
        return groupRepo.findFirstByNameIgnoreCase(name).orElseGet(() -> groupRepo.save(newGroup(name)));
    }

    /** a group of that name, in the first colour of the set no group has yet, after the others */
    private QuestGroup newGroup(String name) {
        List<QuestGroup> all = groupRepo.findAll();
        Set<String> used = new HashSet<>();
        all.forEach(g -> { if (g.getColor() != null) used.add(g.getColor().toUpperCase(Locale.ROOT)); });
        QuestGroup g = new QuestGroup();
        g.setName(name);
        g.setColor(PALETTE.stream().filter(c -> !used.contains(c.toUpperCase(Locale.ROOT))).findFirst()
            .orElse(PALETTE.get(all.size() % PALETTE.size())));
        g.setSortOrder(all.stream().mapToInt(QuestGroup::getSortOrder).max().orElse(0) + 1);
        return g;
    }

    private static QuestDto.Group group(QuestGroup g) {
        QuestDto.Group d = new QuestDto.Group();
        d.id = g.getId(); d.name = g.getName(); d.color = g.getColor(); d.sortOrder = g.getSortOrder();
        return d;
    }

    // ── reading rows ────────────────────────────────────────────────────────

    /** the columns of a quest row; the note only when asked */
    private static String columns(boolean note) {
        return "SELECT q.id, q.parent_id, q.group_id, q.title, " + (note ? "q.note" : "NULL::text AS note")
            + ", (q.note IS NOT NULL) AS has_note, q.status, q.due_on, q.done_at, q.tracked, q.sort_order, q.created_at FROM quests q";
    }

    private static QuestDto.Node row(ResultSet rs, int n) throws SQLException {
        QuestDto.Node q = new QuestDto.Node();
        q.id = rs.getObject("id", UUID.class);
        q.parentId = rs.getObject("parent_id", UUID.class);
        q.groupId = rs.getObject("group_id", UUID.class);
        q.title = rs.getString("title");
        q.note = rs.getString("note");
        q.hasNote = rs.getBoolean("has_note");
        q.status = rs.getString("status");
        q.dueOn = rs.getObject("due_on", LocalDate.class);
        q.doneAt = rs.getObject("done_at", LocalDateTime.class);
        q.tracked = rs.getBoolean("tracked");
        q.sortOrder = rs.getInt("sort_order");
        q.createdAt = rs.getObject("created_at", LocalDateTime.class);
        return q;
    }

    /** rows into trees: each under its parent; one whose parent is not among the rows is a top */
    private static List<QuestDto.Node> tree(List<QuestDto.Node> rows) {
        Map<UUID, QuestDto.Node> byId = new LinkedHashMap<>();
        rows.forEach(n -> byId.put(n.id, n));
        List<QuestDto.Node> tops = new ArrayList<>();
        for (QuestDto.Node n : byId.values()) {
            QuestDto.Node p = n.parentId == null ? null : byId.get(n.parentId);
            if (p == null) tops.add(n); else p.steps.add(n);
        }
        byId.values().forEach(n -> n.steps.sort(BY_ORDER));
        return tops;
    }

    // ── checks ──────────────────────────────────────────────────────────────

    private Quest get(UUID id) { return repo.findById(id).orElseThrow(() -> new NoSuchElementException("Quest not found: " + id)); }

    private static LocalDateTime now() { return LocalDateTime.now(ZoneOffset.UTC); }

    private static boolean blank(String s) { return s == null || s.isBlank(); }

    private static String text(String s) { return blank(s) ? null : s.strip(); }

    private static String title(String s) {
        if (blank(s)) throw new IllegalArgumentException("title is required");
        String t = s.strip();
        if (t.length() > 300) throw new IllegalArgumentException("title is longer than 300 characters");
        return t;
    }

    private static String groupName(String s) {
        if (blank(s)) throw new IllegalArgumentException("name is required");
        String t = s.strip();
        if (t.length() > 80) throw new IllegalArgumentException("name is longer than 80 characters");
        return t;
    }

    private static String state(String s) {
        String t = s.trim().toUpperCase(Locale.ROOT);
        if (!STATES.contains(t)) throw new IllegalArgumentException("status is OPEN, DONE or DROPPED");
        return t;
    }

    private static String color(String s) {
        String t = s.trim();
        if (!HEX.matcher(t).matches()) throw new IllegalArgumentException("color is #RRGGBB");
        return t.toUpperCase(Locale.ROOT);
    }

    private static LocalDate day(String s) {
        if (blank(s)) return null;
        try { return LocalDate.parse(s.trim()); }
        catch (DateTimeParseException e) { throw new IllegalArgumentException("dueOn is yyyy-MM-dd: " + s); }
    }

    private static UUID uuid(String s, String field) {
        try { return UUID.fromString(s.trim()); }
        catch (IllegalArgumentException e) { throw new IllegalArgumentException(field + " is not an id: " + s); }
    }
}
