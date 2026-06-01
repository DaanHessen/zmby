package dev.zmb2.service.person;

import dev.zmb2.config.GameTime;
import dev.zmb2.domain.person.*;
import dev.zmb2.domain.person.anatomy.Body;
import dev.zmb2.domain.person.anatomy.Brain;
import dev.zmb2.domain.person.enums.*;
import dev.zmb2.domain.person.generators.BodyGenerator;
import dev.zmb2.domain.person.generators.SkillsGenerator;
import dev.zmb2.domain.person.profiles.SkillsProfile;
import dev.zmb2.repository.CountryCodeRepository;
import dev.zmb2.repository.NameProvider;
import dev.zmb2.repository.PersonRepository;
import dev.zmb2.domain.person.generators.IdentityGenerator;
import jakarta.transaction.Transactional;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;

import java.time.LocalDateTime;
import java.util.Date;
import java.util.List;
import java.util.Map;
import java.util.Random;

@Service
@Slf4j
@RequiredArgsConstructor
public class PersonFactory {
    private final PersonRepository personRepository;
    private final CountryCodeRepository countryCodeRepository;
    private final NameProvider nameProvider;
    private final IdentityGenerator identityGenerator;
    private final BodyGenerator bodyGenerator;
    private final SkillsGenerator skillsGenerator;
    private final GameTime gameTime = new GameTime();
    private final Random random = new Random();

    @Transactional
    public Person createPerson() {
        Person person = new Person();
        int age = identityGenerator.generateAge(random);
        GenderType gender = identityGenerator.generateGender(random);
        List<HobbyType> hobbies = identityGenerator.getHobbies(random);

        Body body = generateBody(person, age, gender);
        Identity identity = generateIdentity(person, age, gender);
        person.setBody(body);
        person.setIdentity(identity);
        person.setBrain(generateBrain(person));

        Profession prof = identity.getBackgroundProfile().getProfession();
        int height = body.getHeightCm();
        double weight = body.getWeightKg();

        SkillsProfile skills = skillsGenerator.generateSkills(prof, age, height, weight);

        identity.setHobbies(hobbies);
        identity.setBirthdate(identityGenerator.generateBirthdate(age, gameTime, random));
        identity.setSkills(skills);

        return personRepository.save(person);
    }

    private Brain generateBrain(Person person) {
        // TODO: make smart brain smart brain not dumb
        return person.getBrain();
    }

    private Body generateBody(Person person, int age, GenderType gender) {
        int height = bodyGenerator.generateHeight(age, gender, random);
        double weight = bodyGenerator.generateWeight(age, height, random);
        BloodType bloodType = bodyGenerator.generateBloodType(random);

        Body body = person.getBody();
        body.setHeightCm(height);
        body.setWeightKg(weight);
        body.setBloodType(bloodType);

        return body;
    }

    private Identity generateIdentity(Person person, int age, GenderType gender) {
        // hardcoded to NL until I make world layer
        Map<String, Double> nationalities = countryCodeRepository.getNationalityDistribution("NL");

        CountryCode nationality = identityGenerator.generateNationality(random, nationalities);

        Identity identity = person.getIdentity();
        identity.setAge(age);
        identity.setGender(gender);
        identity.setNationality(nationality);
        identity.setBirthdate(identityGenerator.generateBirthdate(age, gameTime, random));
        identity.setBackgroundProfile(identityGenerator.generateBackgroundProfile(age, random));
        identityGenerator.generateName(random, nameProvider, person);

        return identity;
    }
}

