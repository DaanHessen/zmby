package dev.zmb2.repository;

import dev.zmb2.domain.person.anatomy.ImmuneSystem;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.UUID;

public interface ImmuneSystemRepository extends JpaRepository<ImmuneSystem, UUID> {
}
