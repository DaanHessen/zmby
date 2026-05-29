package dev.zmb2.domain.person;

import dev.zmb2.domain.person.enums.BodyPartType;
import jakarta.persistence.Embeddable;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import lombok.Getter;
import lombok.Setter;

@Embeddable
@Getter
@Setter
public class BodyPartStatus {
    @Enumerated(EnumType.STRING)
    private BodyPartType type;
    private int health;
    private int pain;
    private int bleeding;
    private boolean disabled;
}
