package com.sonic.angels.service;

import com.sonic.angels.model.entity.MediaFile;
import org.springframework.jdbc.core.BatchPreparedStatementSetter;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.sql.PreparedStatement;
import java.sql.SQLException;
import java.sql.Timestamp;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

/**
 * Where files were taken, for those whose camera did not write it down: positions worked out from the picture and from what
 * is known of that day. They are kept apart from the cameras' own (MediaFile.locationSource) and never replace one, so they can be
 * corrected, or taken back as a set, at any time. Also the points of the map.
 */
@Service
public class MediaPlaceService {

    /** A file at a place: how sure that is (0–100) and what it rests on. */
    public record Photo(UUID id, Integer confidence, String note) {}

    /** One place and the files taken within {@code accuracyM} metres of the point. */
    public record Place(Double latitude, Double longitude, Integer accuracyM, String name, String address,
                        String street, String district, String city, List<Photo> files) {}

    /** {@code kept}: files left as they were, because the camera's own position is on them or they are not there. */
    public record Result(int updated, List<UUID> kept) {}

    /** One point of the map: how many files were taken there, how many of them by estimate, from when to when. */
    public record Point(double lat, double lon, long count, long estimated, String name, LocalDateTime from, LocalDateTime to) {}

    private final JdbcTemplate jdbc;

    public MediaPlaceService(JdbcTemplate jdbc) { this.jdbc = jdbc; }

    private record Row(Place place, Photo photo) {}

    @Transactional
    public Result estimate(List<Place> places) {
        List<Row> rows = new ArrayList<>();
        for (Place p : places == null ? List.<Place>of() : places) {
            if (p.latitude() == null || p.longitude() == null || Math.abs(p.latitude()) > 90 || Math.abs(p.longitude()) > 180)
                throw new IllegalArgumentException("latitude / longitude missing or out of range: " + p.name());
            if (p.name() == null || p.name().isBlank()) throw new IllegalArgumentException("a place needs a name");
            for (Photo f : p.files() == null ? List.<Photo>of() : p.files()) if (f.id() != null) rows.add(new Row(p, f));
        }
        LocalDateTime now = LocalDateTime.now();
        int[] hit = batch("UPDATE media_files SET latitude = ?, longitude = ?, location_source = '" + MediaFile.ESTIMATE + "', displayed_address = ?, updated_at = ?"
            + " WHERE id = ? AND (latitude IS NULL OR longitude IS NULL OR location_source IS NOT NULL)", rows, (ps, r) -> {
                ps.setDouble(1, r.place().latitude()); ps.setDouble(2, r.place().longitude());
                ps.setString(3, cut(r.place().name(), 255)); ps.setTimestamp(4, Timestamp.valueOf(now)); ps.setObject(5, r.photo().id());
            });
        List<Row> done = new ArrayList<>(); List<UUID> kept = new ArrayList<>();
        for (int i = 0; i < rows.size(); i++) if (hit[i] > 0) done.add(rows.get(i)); else kept.add(rows.get(i).photo().id());
        batch("DELETE FROM media_location_detail WHERE media_file_id = ?", done, (ps, r) -> ps.setObject(1, r.photo().id()));
        batch("INSERT INTO media_location_detail (media_file_id, place_name, formatted_address, street, district, city, accuracy_m, confidence, note)"
            + " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", done, (ps, r) -> {
                Place p = r.place(); ps.setObject(1, r.photo().id()); ps.setString(2, cut(p.name(), 255)); ps.setString(3, p.address());
                ps.setString(4, cut(p.street(), 255)); ps.setString(5, cut(p.district(), 255)); ps.setString(6, cut(p.city(), 255));
                ps.setObject(7, p.accuracyM(), java.sql.Types.INTEGER); ps.setObject(8, r.photo().confidence(), java.sql.Types.INTEGER); ps.setString(9, r.photo().note());
            });
        return new Result(done.size(), kept);
    }

    /** Take estimates back: these files have no position again. A camera's own position stays. */
    @Transactional
    public int clear(List<UUID> ids) {
        if (ids == null || ids.isEmpty()) return 0;
        UUID[] a = ids.toArray(UUID[]::new);
        jdbc.update("DELETE FROM media_location_detail d USING media_files m WHERE m.id = d.media_file_id AND m.location_source IS NOT NULL AND m.id = ANY(?)", ps -> ps.setArray(1, ps.getConnection().createArrayOf("uuid", a)));
        return jdbc.update("UPDATE media_files SET latitude = NULL, longitude = NULL, location_source = NULL, displayed_address = NULL, updated_at = now()"
            + " WHERE location_source IS NOT NULL AND id = ANY(?)", ps -> ps.setArray(1, ps.getConnection().createArrayOf("uuid", a)));
    }

    /** What the estimate of this file rests on; empty when there is none. */
    public String note(UUID id) {
        return jdbc.query("SELECT note FROM media_location_detail WHERE media_file_id = ? AND note IS NOT NULL", (rs, i) -> rs.getString(1), id).stream().findFirst().orElse("");
    }

    /** The map: files taken at the same spot (to about a metre) are one point. Social Media pictures and assets stay out, as in search. */
    public List<Point> points() {
        return jdbc.query("SELECT round(latitude::numeric, 5) AS lat, round(longitude::numeric, 5) AS lon, count(*) AS n,"
            + " count(location_source) AS est, max(displayed_address) AS name,"
            + " min(effective_date) FILTER (WHERE effective_date >= '1900-01-01') AS since, max(effective_date) AS until"
            + " FROM media_files WHERE latitude IS NOT NULL AND longitude IS NOT NULL"
            + " AND (media_category IS NULL OR media_category NOT IN ('SOCIAL', 'ASSET')) GROUP BY 1, 2 ORDER BY n",
            (rs, i) -> new Point(rs.getDouble("lat"), rs.getDouble("lon"), rs.getLong("n"), rs.getLong("est"), rs.getString("name"),
                time(rs.getTimestamp("since")), time(rs.getTimestamp("until"))));
    }

    private static LocalDateTime time(Timestamp t) { return t == null ? null : t.toLocalDateTime(); }
    private static String cut(String s, int n) { return s == null || s.length() <= n ? s : s.substring(0, n); }

    private interface Fill { void set(PreparedStatement ps, Row r) throws SQLException; }

    private int[] batch(String sql, List<Row> rows, Fill fill) {
        if (rows.isEmpty()) return new int[0];
        return jdbc.batchUpdate(sql, new BatchPreparedStatementSetter() {
            @Override public void setValues(PreparedStatement ps, int i) throws SQLException { fill.set(ps, rows.get(i)); }
            @Override public int getBatchSize() { return rows.size(); }
        });
    }
}
