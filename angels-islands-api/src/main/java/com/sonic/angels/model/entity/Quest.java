package com.sonic.angels.model.entity;

import jakarta.persistence.*;

import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.ZoneOffset;
import java.util.UUID;

/**
 * A quest (nhiệm vụ) of the Nhiệm vụ tab: something he has to get done, kept like a quest in a game. A quest can hold
 * steps (nhiệm vụ con) and a step steps of its own: a step is a quest whose parent is set. Only the top of a tree sits
 * in a group and can be tracked (shown first, as what he is on now).
 *
 * status: OPEN (still to do), DONE, DROPPED (given up), plain text checked by QuestService. How the three move along a
 * tree (a quest is done when its last open step is, closing a quest closes the steps still open under it) is
 * QuestService's. note: how to go about it — what to bring, where, what it costs, the sources — written when it is
 * filled in. dueOn: only a real deadline. doneAt: when it was done or given up.
 */
@Entity
@Table(name = "quests", indexes = {
    @Index(name = "idx_quest_parent", columnList = "parent_id"),
    @Index(name = "idx_quest_status", columnList = "status")
})
public class Quest extends BaseEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "parent_id")
    private Quest parent;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "group_id")
    private QuestGroup group;

    @Column(name = "title", nullable = false, length = 300)
    private String title;

    @Column(name = "note", columnDefinition = "TEXT")
    private String note;

    @Column(name = "status", nullable = false, length = 10)
    private String status = "OPEN";

    @Column(name = "due_on")
    private LocalDate dueOn;

    @Column(name = "done_at")
    private LocalDateTime doneAt;

    @Column(name = "tracked", nullable = false)
    private boolean tracked = false;

    @Column(name = "sort_order", nullable = false)
    private int sortOrder = 0;

    /** quests keep their times in UTC (the web shows them in Vietnam time) */
    @Override
    protected LocalDateTime clock() { return LocalDateTime.now(ZoneOffset.UTC); }

    public UUID getId() { return id; }
    public void setId(UUID id) { this.id = id; }
    public Quest getParent() { return parent; }
    public void setParent(Quest parent) { this.parent = parent; }
    public QuestGroup getGroup() { return group; }
    public void setGroup(QuestGroup group) { this.group = group; }
    public String getTitle() { return title; }
    public void setTitle(String title) { this.title = title; }
    public String getNote() { return note; }
    public void setNote(String note) { this.note = note; }
    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }
    public LocalDate getDueOn() { return dueOn; }
    public void setDueOn(LocalDate dueOn) { this.dueOn = dueOn; }
    public LocalDateTime getDoneAt() { return doneAt; }
    public void setDoneAt(LocalDateTime doneAt) { this.doneAt = doneAt; }
    public boolean isTracked() { return tracked; }
    public void setTracked(boolean tracked) { this.tracked = tracked; }
    public int getSortOrder() { return sortOrder; }
    public void setSortOrder(int sortOrder) { this.sortOrder = sortOrder; }
}
