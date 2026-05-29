package dev.zmb2.repository;

import dev.zmb2.domain.person.Wound;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.UUID;

public interface WoundRepository extends JpaRepository<Wound, UUID> {
}
