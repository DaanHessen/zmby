package dev.zmb2.domain.person.anatomy;

import dev.zmb2.domain.core.BaseEntity;
import dev.zmb2.domain.person.Wound;
import dev.zmb2.domain.person.enums.BloodType;
import dev.zmb2.domain.person.profiles.HealthProfile;
import dev.zmb2.domain.person.profiles.StatsProfile;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

import java.util.ArrayList;
import java.util.List;

@Entity
@Getter
@Setter
public class Body extends BaseEntity {
    private int heightCm;
    private double weightKg;
    private double coreTemperature = 37.0;
    
    @Enumerated(EnumType.STRING)
    private BloodType bloodType;

    @Embedded
    private StatsProfile stats = new StatsProfile();

    @Embedded
    private HealthProfile health = new HealthProfile();

    @Embedded
    private Metabolism metabolism = new Metabolism();

    @OneToMany(cascade = CascadeType.ALL, orphanRemoval = true)
    @JoinColumn(name = "body_id")
    private List<Wound> wounds = new ArrayList<>();
}
