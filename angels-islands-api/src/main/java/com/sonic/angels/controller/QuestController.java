package com.sonic.angels.controller;

import com.sonic.angels.model.dto.QuestDto;
import com.sonic.angels.service.QuestService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;
import java.util.UUID;

/** The Nhiệm vụ tab: quests with their steps, in groups. Written by Claude from what he asks for (a whole quest in one
 *  POST), ticked and edited on sonic-hub-web. How states move along a tree: QuestService. */
@RestController
@RequestMapping("/api/quests")
public class QuestController {

    private final QuestService quests;

    public QuestController(QuestService quests) { this.quests = quests; }

    /** The quests at the top of their trees, each with all its steps. state: open (default), closed (done or given
     *  up, the latest first) or all. inclNote: the notes too. */
    @GetMapping
    public List<QuestDto.Node> list(@RequestParam(defaultValue = "open") String state,
                                    @RequestParam(defaultValue = "false") boolean inclNote) {
        return quests.list(state, inclNote);
    }

    @GetMapping("/groups")
    public List<QuestDto.Group> groups() { return quests.groups(); }

    @GetMapping("/{id}")
    public QuestDto.Node get(@PathVariable UUID id) { return quests.detail(id); }

    @PostMapping
    public QuestDto.Node create(@RequestBody QuestDto.Request r) { return quests.create(r); }

    @PutMapping("/{id}")
    public QuestDto.Node update(@PathVariable UUID id, @RequestBody QuestDto.Request r) { return quests.update(id, r); }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable UUID id) { quests.delete(id); return ResponseEntity.noContent().build(); }

    @PostMapping("/groups")
    public QuestDto.Group createGroup(@RequestBody QuestDto.GroupRequest r) { return quests.createGroup(r); }

    @PutMapping("/groups/{id}")
    public QuestDto.Group updateGroup(@PathVariable UUID id, @RequestBody QuestDto.GroupRequest r) { return quests.updateGroup(id, r); }

    @DeleteMapping("/groups/{id}")
    public ResponseEntity<Void> deleteGroup(@PathVariable UUID id) { quests.deleteGroup(id); return ResponseEntity.noContent().build(); }

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<Map<String, String>> bad(IllegalArgumentException e) { return ResponseEntity.badRequest().body(Map.of("error", e.getMessage())); }
}
