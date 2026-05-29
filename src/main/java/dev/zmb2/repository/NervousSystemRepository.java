package dev.zmb2.repository;

import dev.zmb2.domain.person.anatomy.NervousSystem;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.UUID;

public interface NervousSystemRepository extends JpaRepository<NervousSystem, UUID> {
}
