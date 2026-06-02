package dev.zmb2.domain.person.generators;

import dev.zmb2.config.GameTime;
import dev.zmb2.domain.person.BackgroundProfile;
import dev.zmb2.domain.person.CountryCode;
import dev.zmb2.domain.person.Identity;
import dev.zmb2.domain.person.Nationality;
import dev.zmb2.domain.person.enums.*;
import dev.zmb2.domain.world.CountryDemographics;
import dev.zmb2.repository.NameProvider;
import dev.zmb2.repository.NationalityProvider;
import lombok.AllArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
@Slf4j
@AllArgsConstructor
public class IdentityGenerator {
    public static final double BASE_MEDIAN_AGE = 42.3;
    public static final double BASE_LIFE_EXPECTANCY_MALE = 82.2;
    public static final double BASE_LIFE_EXPECTANCY_FEMALE = 85.6;
    public static final int MEDIAN_AGE_INFLUENCE_PCT = 70;
    public static final int LIFE_EXPECTANCY_INFLUENCE_PCT = 30;

    private final Random random = new Random();
    private final NationalityGenerator nationalityGenerator;

    public Identity generate(int age, GenderType gender, NationalityProvider nationalityProvider, NameProvider nameProvider, GameTime gameTime) {
        Nationality nationality = nationalityGenerator.generate(new CountryCode("NL"));
        Date birthdate = generateBirthdate(age, gameTime, random);
        BackgroundProfile backgroundProfile = generateBackgroundProfile(age, random);
        List<HobbyType> hobbies = getHobbies(random);
        String[] name = generateName(random, nameProvider, nationality.getBirthCountry(), gender);
        
        return new Identity(name[0], name[1], name[2], birthdate, age, nationality, gender, backgroundProfile, hobbies);
    }

    public int generateAge(Random random, CountryDemographics demographics, GenderType gender) {
        double ageScale = getAgeScale(demographics, gender);

        double shift = (ageScale - 1.0) * 50.0;
        shift = Math.clamp(shift, -15.0, 15.0);

        double roll = random.nextDouble() * 100.0;
        roll += shift;
        roll = Math.clamp(roll, 0.0, 99.999);

        AgeGroup ageGroup;

        if (roll < 4) {
            ageGroup = AgeGroup.INFANT;
        } else if (roll < 13) {
            ageGroup = AgeGroup.CHILD;
        } else if (roll < 21) {
            ageGroup = AgeGroup.TEEN;
        } else if (roll < 36) {
            ageGroup = AgeGroup.YOUNG_ADULT;
        } else if (roll < 61) {
            ageGroup = AgeGroup.ADULT;
        } else if (roll < 81) {
            ageGroup = AgeGroup.MIDDLE_AGED;
        } else if (roll < 96) {
            ageGroup = AgeGroup.SENIOR;
        } else {
            ageGroup = AgeGroup.ELDERLY;
        }

        return switch (ageGroup) {
            case INFANT -> random.nextInt(AgeGroup.INFANT.getMinAge(), AgeGroup.INFANT.getMaxAge() + 1);
            case CHILD -> random.nextInt(AgeGroup.CHILD.getMinAge(), AgeGroup.CHILD.getMaxAge() + 1);
            case TEEN -> random.nextInt(AgeGroup.TEEN.getMinAge(), AgeGroup.TEEN.getMaxAge() + 1);
            case YOUNG_ADULT -> random.nextInt(AgeGroup.YOUNG_ADULT.getMinAge(), AgeGroup.YOUNG_ADULT.getMaxAge() + 1);
            case ADULT -> random.nextInt(AgeGroup.ADULT.getMinAge(), AgeGroup.ADULT.getMaxAge() + 1);
            case MIDDLE_AGED -> random.nextInt(AgeGroup.MIDDLE_AGED.getMinAge(), AgeGroup.MIDDLE_AGED.getMaxAge() + 1);
            case SENIOR -> random.nextInt(AgeGroup.SENIOR.getMinAge(), AgeGroup.SENIOR.getMaxAge() + 1);
            case ELDERLY -> random.nextInt(AgeGroup.ELDERLY.getMinAge(), AgeGroup.ELDERLY.getMaxAge() + 1);
        };
    }

    private static double getAgeScale(CountryDemographics demographics, GenderType gender) {
        double medianAge = demographics.getMedianAge();
        double lifeExpectancy;
        double lifeExpectancyScale;

        if (gender == GenderType.MALE) {
            lifeExpectancy = demographics.getLifeExpectancyMale();
            lifeExpectancyScale = lifeExpectancy / BASE_LIFE_EXPECTANCY_MALE;
        } else {
            lifeExpectancy = demographics.getLifeExpectancyFemale();
            lifeExpectancyScale = lifeExpectancy / BASE_LIFE_EXPECTANCY_FEMALE;
        }

        double medianAgeScale = medianAge / BASE_MEDIAN_AGE;

        return (MEDIAN_AGE_INFLUENCE_PCT / 100.0) * medianAgeScale + (LIFE_EXPECTANCY_INFLUENCE_PCT / 100.0) * lifeExpectancyScale;
    }

    private Date generateBirthdate(int age, GameTime time, Random random) {
        Calendar calendar = Calendar.getInstance();
        calendar.set(time.getYear(), time.getMonth() - 1, time.getDay(), time.getHour(), time.getMinute(), 0);

        calendar.add(Calendar.YEAR, -age);

        calendar.add(Calendar.DAY_OF_YEAR, -random.nextInt(365));

        calendar.add(Calendar.HOUR_OF_DAY, -random.nextInt(24));
        calendar.add(Calendar.MINUTE, -random.nextInt(60));
        calendar.add(Calendar.SECOND, -random.nextInt(60));

        return calendar.getTime();
    }

    public GenderType generateGender(Random random) {
        return GenderType.values()[random.nextInt(GenderType.values().length)];
    }

//    private CountryCode generateNationality(Random random, Map<String, Double> probabilities) {
//        double roll = random.nextDouble();
//
//        for (Map.Entry<String, Double> entry : probabilities.entrySet()) {
//            roll -= entry.getValue();
//            if (roll <= 0) {
//                return new CountryCode(entry.getKey());
//            }
//        }
//
//        // because NL is arguably the best country of the world (just my unbiased opinion)
//        return new CountryCode("NL");
//    }

    private List<HobbyType> getHobbies(Random random) {
        int roll = random.nextInt(100);

        if (roll < 1) { return generateHobbies(random.nextInt(3,8), random); }
        else if (roll < 15) { return generateHobbies(random.nextInt(2,5), random); }
        else if (roll < 30) { return generateHobbies(random.nextInt(1,4), random); }
        else if (roll < 60) { return generateHobbies(random.nextInt(1,3), random); }
        else { return generateHobbies(random.nextInt(1,3), random); }
    }

    private String[] generateName(Random random, NameProvider nameProvider, CountryCode nationality, GenderType gender) {
        String[] name = new String[3];

        List<String> firsts = nameProvider.getFirstNames(nationality, gender);
        List<String> middles = nameProvider.getMiddleNames(nationality, gender);
        List<String> last = nameProvider.getLastNames(nationality);

        name[0] = firsts.get(random.nextInt(firsts.size()));
        name[2] = last.get(random.nextInt(last.size()));

        double roll = random.nextDouble();

        if (roll < 0.85) {
            name[1] = null;
        } else if (roll < 0.97) {
            String mid = middles.get(random.nextInt(middles.size()));
            int retries = 0;
            while (mid.equals(name[0]) && retries < 15) {
                mid = middles.get(random.nextInt(middles.size()));
                retries++;
            }
            name[1] = mid;
        } else {
            String mid1 = middles.get(random.nextInt(middles.size()));
            int retries1 = 0;
            while (mid1.equals(name[0]) && retries1 < 15) {
                mid1 = middles.get(random.nextInt(middles.size()));
                retries1++;
            }

            String mid2 = middles.get(random.nextInt(middles.size()));
            int retries2 = 0;
            while ((mid2.equals(name[0]) || mid2.equals(mid1)) && retries2 < 15) {
                mid2 = middles.get(random.nextInt(middles.size()));
                retries2++;
            }

            name[1] = mid1 + " " + mid2;
        }
        return name;
    }

    private BackgroundProfile generateBackgroundProfile(int age, Random random) {
        if (age <= 12) {
            return new BackgroundProfile(
                    EmploymentStatus.CHILD,
                    Profession.NONE
            );
        }

        if (age <= 17) {
            return generateTeenBackground(age, random);
        }

        if (age >= 67) {
            return generateElderlyBackground(random);
        }

        return generateAdultBackground(age, random);
    }

    private BackgroundProfile generateTeenBackground(int age, Random random) {
        int roll = random.nextInt(100);
        List<Profession> professions = Profession.getTeenProfessions(age);

        if (roll < 50) {
            return new BackgroundProfile(
                    EmploymentStatus.STUDENT,
                    Profession.NONE);
        } else {
            return new BackgroundProfile(
                    EmploymentStatus.WORKING,
                    professions.get(random.nextInt(professions.size()))
            );
        }

    }

    private BackgroundProfile generateAdultBackground(int age, Random random) {
        int roll = random.nextInt(100);
        List<Profession> professions = Profession.getWorkingProfessions(age);

        if (roll < 15) {
            return new BackgroundProfile(
                    EmploymentStatus.UNEMPLOYED,
                    professions.get(random.nextInt(professions.size()))
            );
        } else {
            return new BackgroundProfile(
                    EmploymentStatus.WORKING,
                    professions.get(random.nextInt(professions.size()))
            );
        }
    }


    private BackgroundProfile generateElderlyBackground(Random random) {
        int roll = random.nextInt(100);
        List<Profession> professions = Profession.getElderlyProfessions();

        if (roll < 10) {
            return new BackgroundProfile(
                    EmploymentStatus.WORKING,
                    professions.get(random.nextInt(professions.size()))
            );
        } else {
            return new BackgroundProfile(
                    EmploymentStatus.RETIRED,
                    professions.get(random.nextInt(professions.size()))
            );
        }
    }

    private List<HobbyType> generateHobbies(int count, Random random) {
        List<HobbyType> hobbies = new ArrayList<>();
        for (int i = 0; i < count; i++) {
            hobbies.add(HobbyType.values()[random.nextInt(HobbyType.values().length)]);
        }
        return hobbies;
    }
}
