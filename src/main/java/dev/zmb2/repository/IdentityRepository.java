package dev.zmb2.repository;

import org.springframework.data.jpa.repository.JpaRepository;

import java.util.UUID;

public interface IdentityRepository extends JpaRepository<UUID, UUID> {
}
