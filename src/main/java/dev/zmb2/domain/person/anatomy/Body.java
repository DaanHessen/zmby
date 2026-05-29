package dev.zmb2.domain.person.anatomy;

import dev.zmb2.domain.core.BaseEntity;
import dev.zmb2.domain.person.Wound;
import dev.zmb2.domain.person.enums.BloodType;
import dev.zmb2.domain.person.enums.GenderType;
import dev.zmb2.domain.person.profiles.HealthProfile;
import dev.zmb2.domain.person.profiles.StatsProfile;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.RequiredArgsConstructor;
import lombok.Setter;

import java.util.ArrayList;
import java.util.List;
import java.util.Objects;
import java.util.Random;

@Entity
@Getter
@Setter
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

    public int generateHeight(int age, GenderType gender, Random random) {
        int min;
        int max;

        switch (age) {
            case 0 -> { min = 45; max = 55; }
            case 1 -> { min = 70; max = 80; }
            case 2 -> { min = 82; max = 93; }
            case 3 -> { min = 90; max = 100; }
            case 4 -> { min = 98; max = 108; }
            case 5 -> { min = 105; max = 115; }
            case 6 -> { min = 112; max = 122; }
            case 7, 8 -> { min = 118; max = 135; }
            case 9, 10 -> { min = 128; max = 145; }
            case 11, 12 -> { min = 138; max = 158; }
            case 13, 14 -> {
                if (gender == GenderType.MALE) {
                    min = 150;
                    max = 178;
                } else {
                    min = 148;
                    max = 172;
                }
            }
            case 15, 16 -> {
                if (gender == GenderType.MALE) {
                    min = 160;
                    max = 188;
                } else {
                    min = 150;
                    max = 176;
                }
            }
            default -> {
                if (age >= 65) {
                    if (gender == GenderType.MALE) {
                        min = 155;
                        max = 180;
                    } else {
                        min = 145;
                        max = 172;
                    }
                } else {
                    if (gender == GenderType.MALE) {
                        min = 162;
                        max = 190;
                    } else {
                        min = 150;
                        max = 178;
                    }
                }
            }
        }

        return random.nextInt(max - min + 1) + min;
    }

    public double generateWeight(int age, int heightCm, Random random) {
        double min;
        double max;
        double bmi;

        if (age >= 18) {
            bmi = 25.0 + (random.nextGaussian() * 3.5);
            bmi = Math.clamp(bmi, 19.0, 35.0);
        } else {
            switch (age) {
                case 0 -> {
                    min = 13;
                    max = 18;
                }
                case 1, 2 -> {
                    min = 14;
                    max = 19;
                }
                case 3, 4, 5, 6, 7, 8, 9 -> {
                    min = 13.5;
                    max = 18.5;
                }
                case 10, 11, 12, 13, 14 -> {
                    min = 15;
                    max = 21;
                }
                case 15, 16, 17 -> {
                    min = 17;
                    max = 26;
                }
                default -> {
                    min = 13;
                    max = 22;
                }
            }

            bmi = random.nextDouble(min, max);
        }

        double weight = bmi * Math.pow((heightCm / 100.0), 2);
        return Math.round(weight * 10.0) / 10.0;
    }

    public BloodType generateBloodType(Random random) {
        int roll = random.nextInt(0, 100);

        if (roll < 38) { return BloodType.O_POS; }
        else if (roll < 72) { return BloodType.A_POS; }
        else if (roll < 81) { return BloodType.B_POS; }
        else if (roll < 88) { return BloodType.O_NEG; }
        else if (roll < 94) { return BloodType.A_NEG; }
        else if (roll < 97) { return BloodType.AB_POS; }
        else if (roll < 99) { return BloodType.B_NEG; }
        else { return BloodType.AB_NEG; }
    }
}
