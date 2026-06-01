package dev.zmb2.domain.person.generators;

import dev.zmb2.domain.person.Person;
import dev.zmb2.domain.person.Skill;
import dev.zmb2.domain.person.enums.Profession;
import dev.zmb2.domain.person.enums.SkillType;
import dev.zmb2.domain.person.profiles.SkillsProfile;
import dev.zmb2.domain.person.skills.IdentityModifier;
import dev.zmb2.domain.person.skills.SkillModifier;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Service
@Slf4j
public class SkillsGenerator {
    public SkillsProfile generateSkills(Profession profession, int age, int height, double weight) {
        Map<SkillType, Skill> skills = new HashMap<>();

        List<SkillModifier> modifiers = new ArrayList<>();
        modifiers.add(
                new IdentityModifier()
        );

        for (SkillModifier modifier : modifiers) {
            modifier.apply(skills, profession, age, height, weight);
        }

        SkillsProfile profile = new SkillsProfile();
        profile.setSkills(skills);

        return profile;
    }
}
