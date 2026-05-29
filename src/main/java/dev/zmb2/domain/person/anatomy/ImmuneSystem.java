package dev.zmb2.domain.person.anatomy;

import dev.zmb2.domain.core.BaseEntity;
import dev.zmb2.domain.person.Infection;
import jakarta.persistence.CascadeType;
import jakarta.persistence.Entity;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.OneToMany;
import lombok.Getter;
import lombok.Setter;

import java.util.ArrayList;
import java.util.List;

@Entity
@Getter
@Setter
public class ImmuneSystem extends BaseEntity {
    private int immunityStrength = 100;
    
    @OneToMany(cascade = CascadeType.ALL, orphanRemoval = true)
    @JoinColumn(name = "immune_system_id")
    private List<Infection> infections = new ArrayList<>();
}
