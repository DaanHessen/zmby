package dev.zmb2.service.person;

import dev.zmb2.config.GameTime;
import dev.zmb2.domain.person.*;
import dev.zmb2.domain.person.anatomy.Body;
import dev.zmb2.domain.person.anatomy.Brain;
import dev.zmb2.domain.person.enums.BloodType;
import dev.zmb2.domain.person.enums.GenderType;
import dev.zmb2.domain.person.enums.HobbyType;
import dev.zmb2.repository.CountryCodeRepository;
import dev.zmb2.repository.NameProvider;
import dev.zmb2.repository.PersonRepository;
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
    private final GameTime gameTime = new GameTime();
    private final Random random = new Random();

    @Transactional
    public Person createPerson() {
        Person person = new Person();
        int age = person.getIdentity().generateAge(random);
        Date birthdate = person.getIdentity().generateBirthdate(age, gameTime, random);

        List<HobbyType> hobbies = person.getIdentity().getHobbies(random);

        GenderType gender = person.getIdentity().generateGender(random);

        person.setBody(generateBody(person, age, gender));
        person.setIdentity(generateIdentity(person, age, gender));
        person.setBrain(generateBrain(person));
        person.getIdentity().getSkills().generateSkills(person);
        person.getIdentity().setHobbies(hobbies);
        return personRepository.save(person);
    }

    private Brain generateBrain(Person person) {
        // TODO: make smart brain smart brain not dumb
        return person.getBrain();
    }

    private Body generateBody(Person person, int age, GenderType gender) {
        int height = person.getBody().generateHeight(age, gender, random);
        double weight = person.getBody().generateWeight(age, height, random);
        BloodType bloodType = person.getBody().generateBloodType(random);

        Body body = person.getBody();
        body.setHeightCm(height);
        body.setWeightKg(weight);
        body.setBloodType(bloodType);

        return body;
    }

    private Identity generateIdentity(Person person, int age, GenderType gender) {
        // hardcoded to NL until I make world layer
        Map<String, Double> nationalities = countryCodeRepository.getNationalityDistribution("NL");

        CountryCode nationality = person.getIdentity().generateNationality(random, nationalities);

        Identity identity = person.getIdentity();
        identity.setAge(age);
        identity.setGender(gender);
        identity.setNationality(nationality);
        identity.setBirthdate(identity.generateBirthdate(age, gameTime, random));
        identity.generateBackgroundProfile(age, random);
        person.getIdentity().generateName(random, nameProvider);

        return identity;
    }
}
