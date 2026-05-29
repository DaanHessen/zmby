package dev.zmb2.domain.person;

import dev.zmb2.domain.core.BaseEntity;
import dev.zmb2.domain.person.enums.*;
import dev.zmb2.domain.person.profiles.SkillsProfile;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

import java.util.*;

@Entity
@Getter
@Setter
public class Identity extends BaseEntity {
    private String firstname;
    private String middlename;
    private String surname;
    private int age;

    @Embedded
    private CountryCode nationality;

//    private UUID fatherId;
//    private UUID motherId;

    @Enumerated(EnumType.STRING)
    private GenderType gender;

    @Embedded
    private BackgroundProfile backgroundProfile;

    @Embedded
    private SkillsProfile skills = new SkillsProfile();

    @ElementCollection(targetClass = TraitType.class)
    @Enumerated(EnumType.STRING)
    @CollectionTable(name = "identity_traits", joinColumns = @JoinColumn(name = "identity_id"))
    private List<TraitType> traits = new ArrayList<>();

    @ElementCollection(targetClass = HobbyType.class)
    @Enumerated(EnumType.STRING)
    @CollectionTable(name = "identity_hobbies", joinColumns = @JoinColumn(name = "identity_id"))
    private List<HobbyType> hobbies = new ArrayList<>();

    public int generateAge(Random random) {
        int roll = random.nextInt(0, 100);

        if (roll < 2) {
            return random.nextInt(0, 5);
        } else if (roll < 10) {
            return random.nextInt(6, 18);
        } else if (roll < 75) {
            return random.nextInt(19, 51);
        } else if (roll < 95) {
            return random.nextInt(52, 66);
        } else {
            return random.nextInt(67, 100);
        }
    }

    public GenderType generateGender(Random random) {
        return GenderType.values()[random.nextInt(GenderType.values().length)];
    }

    public CountryCode generateNationality(Random random, Map<String, Double> probabilities) {
        double roll = random.nextDouble();

        for (Map.Entry<String, Double> entry : probabilities.entrySet()) {
            roll -= entry.getValue();
            if (roll <= 0) {
                return new CountryCode(entry.getKey());
            }
        }

        // because NL is arguably the best country of the world (just my unbiased opinion)
        return new CountryCode("NL");
    }

    public void generateName(Random random, NameProvider nameProvider) {
        List<String> firsts = nameProvider.getFirstNames(this.nationality, this.gender);
        List<String> middles = nameProvider.getMiddleNames(this.nationality, this.gender);
        List<String> lasts = nameProvider.getLastNames(this.nationality);

        this.firstname = firsts.get(random.nextInt(firsts.size()));
        this.surname = lasts.get(random.nextInt(lasts.size()));

        double roll = random.nextDouble();

        if (roll < 0.85) {
            this.middlename = null;
        } else if (roll < 0.97) {
            String mid = middles.get(random.nextInt(middles.size()));
            int retries = 0;
            while (mid.equals(this.firstname) && retries < 15) {
                mid = middles.get(random.nextInt(middles.size()));
                retries++;
            }
            this.middlename = mid;
        } else {
            String mid1 = middles.get(random.nextInt(middles.size()));
            int retries1 = 0;
            while (mid1.equals(this.firstname) && retries1 < 15) {
                mid1 = middles.get(random.nextInt(middles.size()));
                retries1++;
            }

            String mid2 = middles.get(random.nextInt(middles.size()));
            int retries2 = 0;
            while ((mid2.equals(this.firstname) || mid2.equals(mid1)) && retries2 < 15) {
                mid2 = middles.get(random.nextInt(middles.size()));
                retries2++;
            }

            this.middlename = mid1 + " " + mid2;
        }
    }

    public void generateBackgroundProfile(int age, Random random) {
        if (age <= 12) {
            this.backgroundProfile = new BackgroundProfile(
                    EmploymentStatus.CHILD,
                    Profession.NONE
            );
            return;
        }

        if (age <= 17) {
            this.backgroundProfile = generateTeenBackground(age, random);
            return;
        }

        if (age >= 67) {
            this.backgroundProfile = generateElderlyBackground(random);
            return;
        }

        this.backgroundProfile = generateAdultBackground(age, random);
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
}