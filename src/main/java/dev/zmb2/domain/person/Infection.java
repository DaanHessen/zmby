package dev.zmb2.domain.person;

import dev.zmb2.domain.core.BaseEntity;
import dev.zmb2.domain.person.enums.BodyPartType;
import dev.zmb2.domain.person.enums.InfectionType;
import jakarta.persistence.Entity;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import lombok.Getter;
import lombok.Setter;

@Entity
@Getter
@Setter
public class Infection extends BaseEntity {
    @Enumerated(EnumType.STRING)
    private InfectionType type;
    private int severity;
    private int duration;
    private boolean curable;

    @Enumerated(EnumType.STRING)
    private BodyPartType bodyPart;

    public void decreaseDuration(int amount) {
        this.duration = Math.max(0, this.duration - amount);
    }
}
