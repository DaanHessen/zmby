package dev.zmb2.repository;

import dev.zmb2.domain.person.anatomy.Brain;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.UUID;

public interface NervousSystemRepository extends JpaRepository<Brain, UUID> {
}
