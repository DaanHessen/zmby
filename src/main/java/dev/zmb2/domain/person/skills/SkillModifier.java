package dev.zmb2.domain.person.skills;

import dev.zmb2.domain.person.Identity;
import dev.zmb2.domain.person.Person;
import dev.zmb2.domain.person.Skill;
import dev.zmb2.domain.person.anatomy.Body;
import dev.zmb2.domain.person.anatomy.Brain;
import dev.zmb2.domain.person.enums.Profession;
import dev.zmb2.domain.person.enums.SkillType;

import java.util.Map;

public interface SkillModifier {
    void apply(Map<SkillType, Skill> skills, Identity identity, Body body, Brain brain);

    public default double calculateModifier(double totalModifier, int base) {
        double sigmoid = 1.0 / (1.0 + Math.exp(-totalModifier));

        return sigmoid * base;
    }
}
