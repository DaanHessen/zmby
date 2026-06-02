package dev.zmb2.service.person;

import dev.zmb2.config.GameTime;
import dev.zmb2.domain.person.*;
import dev.zmb2.domain.person.anatomy.Body;
import dev.zmb2.domain.person.anatomy.Brain;
import dev.zmb2.domain.person.enums.*;
import dev.zmb2.domain.person.generators.BodyGenerator;
import dev.zmb2.domain.person.generators.SkillsGenerator;
import dev.zmb2.domain.person.profiles.SkillsProfile;
import dev.zmb2.domain.world.CountryDemographics;
import dev.zmb2.repository.*;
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
    private final NationalityProvider nationalityProvider;
    private final IdentityGenerator identityGenerator;
    private final BodyGenerator bodyGenerator;
    private final SkillsGenerator skillsGenerator;
    private final CountryDemographicsRepository countryDemographicsRepository;
    private final GameTime gameTime = new GameTime();
    private final Random random = new Random();

    public static final String DEFAULT_COUNTRY_CODE = "NL";

    @Transactional
    public Person createPerson() {
        GenderType gender = identityGenerator.generateGender(random);

        CountryDemographics demographics = countryDemographicsRepository.getCountryDemographics(DEFAULT_COUNTRY_CODE);

        int age = identityGenerator.generateAge(random, demographics, gender);

        Body body = bodyGenerator.generate(age, gender, demographics);
        Identity identity = identityGenerator.generate(age, gender, nationalityProvider, nameProvider, gameTime);
        Brain brain = new Brain();

        SkillsProfile skills = skillsGenerator.generateSkills(identity, body, brain);
        identity.assignSkills(skills);

        Person person = new Person(identity, body, brain);

        return personRepository.save(person);
    }
}

