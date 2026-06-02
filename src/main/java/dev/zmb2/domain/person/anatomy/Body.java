package dev.zmb2.domain.person.anatomy;

import dev.zmb2.domain.core.BaseEntity;
import dev.zmb2.domain.person.Wound;
import dev.zmb2.domain.person.enums.BloodType;
import dev.zmb2.domain.person.enums.GenderType;
import dev.zmb2.domain.person.profiles.HealthProfile;
import dev.zmb2.domain.person.profiles.StatsProfile;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.AccessLevel;

import java.util.ArrayList;
import java.util.List;
import java.util.Objects;
import java.util.Random;

@Entity
@Getter
@NoArgsConstructor(access = AccessLevel.PROTECTED)
public class Body extends BaseEntity {
    private int heightCm;
    private double weightKg;
    // TODO: implement temperature (will skip for MVP I guess)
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

    public Body(int heightCm, double weightKg, BloodType bloodType) {
        this.heightCm = heightCm;
        this.weightKg = weightKg;
        this.bloodType = bloodType;
    }
}
