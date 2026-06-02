package dev.zmb2.domain.person.generators;

import dev.zmb2.domain.person.CountryCode;
import dev.zmb2.domain.person.enums.BloodType;
import dev.zmb2.domain.person.enums.GenderType;
import dev.zmb2.domain.person.anatomy.Body;
import dev.zmb2.domain.world.CountryDemographics;
import lombok.extern.slf4j.Slf4j;
import net.datafaker.providers.base.Gender;
import org.springframework.stereotype.Service;

import java.util.Random;

@Service
@Slf4j
public class BodyGenerator {
    public static final double BASE_AVERAGE_HEIGHT_CM_MALE = 176.0;
    public static final double BASE_AVERAGE_HEIGHT_CM_FEMALE = 164.0;
    public static final double BASE_AVERAGE_WEIGHT_KG_MALE = 77.4;
    public static final double BASE_AVERAGE_WEIGHT_KG_FEMALE = 67.2;

    private final Random random = new Random();

    public Body generate(int age, GenderType gender, CountryDemographics demographics) {
        int height = generateHeight(age, gender, random, demographics);
        double weight = generateWeight(age, height, gender, random, demographics);
        BloodType bloodType = generateBloodType(random);
        return new Body(height, weight, bloodType);
    }

    private int generateHeight(int age, GenderType gender, Random random, CountryDemographics demographics) {
        int min;
        int max;

        double scaleFactor;

        if (gender == GenderType.MALE) {
            scaleFactor = demographics.getAverageHeightCmMale() / BASE_AVERAGE_HEIGHT_CM_MALE;
        } else {
            scaleFactor = demographics.getAverageHeightCmFemale() / BASE_AVERAGE_HEIGHT_CM_FEMALE;
        }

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

        min = (int) Math.round(min * scaleFactor);
        max = (int) Math.round(max * scaleFactor);

        return random.nextInt(max - min + 1) + min;
    }

    private double generateWeight(int age, int heightCm, GenderType gender, Random random, CountryDemographics demographics) {
        double min;
        double max;
        double bmi;

        double scaleFactor;

        if (gender == GenderType.MALE) {
            scaleFactor = demographics.getAverageWeightKgMale() / BASE_AVERAGE_WEIGHT_KG_MALE;
        } else {
            scaleFactor = demographics.getAverageWeightKgFemale() / BASE_AVERAGE_WEIGHT_KG_FEMALE;
        }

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

            min = min * scaleFactor;
            max = max * scaleFactor;

            bmi = random.nextDouble(min, max);
        }

        double weight = bmi * Math.pow((heightCm / 100.0), 2);
        return Math.round(weight * 10.0) / 10.0;
    }

    private BloodType generateBloodType(Random random) {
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
