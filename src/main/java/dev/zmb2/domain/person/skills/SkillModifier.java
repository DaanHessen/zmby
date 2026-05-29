package dev.zmb2.domain.person.skills;

import dev.zmb2.domain.person.Person;
import dev.zmb2.domain.person.Skill;
import dev.zmb2.domain.person.enums.SkillType;

import java.util.Map;

public interface SkillModifier {
    void apply(Person person, Map<SkillType, Skill> currentSkills);
}
