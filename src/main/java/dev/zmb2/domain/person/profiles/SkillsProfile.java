package dev.zmb2.domain.person.profiles;

import dev.zmb2.domain.person.Skill;
import dev.zmb2.domain.person.enums.SkillType;
import jakarta.persistence.ElementCollection;
import jakarta.persistence.Embeddable;
import lombok.Getter;
import lombok.Setter;

import java.util.HashMap;
import java.util.Map;

@Embeddable
@Getter
@Setter
public class SkillsProfile {
    private int strength = 5;
    @ElementCollection
    private Map<SkillType, Skill> skills = new HashMap<>();

    public void addXp(SkillType type, int amount) {
        skills.putIfAbsent(type, new Skill());
        skills.get(type).addXp(amount);
    }
}
