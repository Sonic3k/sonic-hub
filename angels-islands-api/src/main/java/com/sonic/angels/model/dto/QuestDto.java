package com.sonic.angels.model.dto;

import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

/** The Nhiệm vụ tab: see {@link com.sonic.angels.model.entity.Quest}. */
public class QuestDto {

    /**
     * Create / update. On update a field left out (null) keeps what is there; a blank note or dueOn clears it.
     * status: OPEN, DONE or DROPPED. dueOn: yyyy-MM-dd.
     * groupId: a group's id ("" for none); group: a group's name, found whatever the case or made — groupId wins.
     * Both only count for a quest at the top of its tree, and so does tracked.
     * parentId: on create, the quest this one is a step of; on update, moves it under that quest ("" to the top).
     * steps: on create only, the steps under it in their order, each a Request of its own (steps of its own included),
     * so a quest is written whole in one call. sortOrder: left out, it goes after the ones already there.
     */
    public static class Request {
        public String title, note, status, dueOn, groupId, group, parentId;
        public Boolean tracked;
        public Integer sortOrder;
        public List<Request> steps;
    }

    /** A quest with its steps, in their order. A list leaves the note out unless asked (inclNote); hasNote says there
     *  is one. One quest always comes with every note. Times are UTC. */
    public static class Node {
        public UUID id, parentId, groupId;
        public String title, note, status;
        public boolean hasNote, tracked;
        public LocalDate dueOn;
        public LocalDateTime doneAt, createdAt;
        public int sortOrder;
        public List<Node> steps = new ArrayList<>();
    }

    public static class Group {
        public UUID id;
        public String name, color;
        public int sortOrder;
    }

    /** name: unique whatever the case; color: #RRGGBB, left out a new group takes the next colour of the set */
    public static class GroupRequest {
        public String name, color;
        public Integer sortOrder;
    }
}
