package dev.zmb2.repository;

import dev.zmb2.domain.person.Infection;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.UUID;

public interface InfectionRepository extends JpaRepository<Infection, UUID> {
}
