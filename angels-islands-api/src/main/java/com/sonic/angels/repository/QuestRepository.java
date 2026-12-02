package com.sonic.angels.repository;

import com.sonic.angels.model.entity.Quest;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.UUID;

/** Quests are read by QuestService a whole tree per statement (a recursive query), never one by one. */
public interface QuestRepository extends JpaRepository<Quest, UUID> {
}
