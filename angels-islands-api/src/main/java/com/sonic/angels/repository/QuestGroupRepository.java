package com.sonic.angels.repository;

import com.sonic.angels.model.entity.QuestGroup;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.Optional;
import java.util.UUID;

public interface QuestGroupRepository extends JpaRepository<QuestGroup, UUID> {

    /** a group named so, whatever the case: "tôm" finds "Tôm" */
    Optional<QuestGroup> findFirstByNameIgnoreCase(String name);
}
