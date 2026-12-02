package com.sonic.angels.model.entity;

import jakarta.persistence.*;

import java.time.LocalDateTime;
import java.time.ZoneOffset;
import java.util.UUID;

/**
 * A group (nhóm) of the Nhiệm vụ tab: how what he has to do is sorted — "Giấy tờ", "Tôm". Only a quest at the top of
 * its tree sits in a group; its steps go with it. A quest in no group was jotted down quickly and waits to be filled
 * in. color: a colour of the 2.4 set (#RRGGBB) for the group's mark.
 */
@Entity
@Table(name = "quest_groups",
    uniqueConstraints = @UniqueConstraint(name = "uk_quest_group_name", columnNames = "name"))
public class QuestGroup extends BaseEntity {

    @Id
    @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;

    @Column(name = "name", nullable = false, length = 80)
    private String name;

    @Column(name = "color", length = 9)
    private String color;

    @Column(name = "sort_order", nullable = false)
    private int sortOrder = 0;

    /** quests keep their times in UTC (the web shows them in Vietnam time) */
    @Override
    protected LocalDateTime clock() { return LocalDateTime.now(ZoneOffset.UTC); }

    public UUID getId() { return id; }
    public void setId(UUID id) { this.id = id; }
    public String getName() { return name; }
    public void setName(String name) { this.name = name; }
    public String getColor() { return color; }
    public void setColor(String color) { this.color = color; }
    public int getSortOrder() { return sortOrder; }
    public void setSortOrder(int sortOrder) { this.sortOrder = sortOrder; }
}
