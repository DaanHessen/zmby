package dev.zmb2.domain.person;

import dev.zmb2.domain.core.BaseEntity;
import dev.zmb2.domain.person.enums.BodyPartType;
import dev.zmb2.domain.person.enums.WoundType;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

import java.util.List;

@Entity
@Getter
@Setter
public class Wound extends BaseEntity {
    @Enumerated(EnumType.STRING)
    private WoundType type;
    private int severity;
    private int duration;
    private int bloodLossPerTick;
    private boolean isBandaged;
    private boolean isTreated;
    private int infectionRisk;

    @Enumerated(EnumType.STRING)
    private BodyPartType bodyPart;

    @OneToMany(cascade = CascadeType.ALL, orphanRemoval = true)
    @JoinColumn(name = "wound_id")
    private List<Infection> infections;
}

