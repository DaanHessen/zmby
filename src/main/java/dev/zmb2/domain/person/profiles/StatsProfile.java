package dev.zmb2.domain.person.profiles;

import jakarta.persistence.Embeddable;
import lombok.Getter;
import lombok.Setter;

@Embeddable
@Getter
@Setter
public class StatsProfile {
    private int intelligence;
    private int endurance;
    private int strength;
    private int agility;
    private double metabolismRate = 1.0;
}
