package dev.zmb2.repository;

import dev.zmb2.domain.person.anatomy.Body;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.UUID;

public interface BodyRepository extends JpaRepository<Body, UUID> {
}
