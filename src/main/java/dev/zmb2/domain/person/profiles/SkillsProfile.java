package dev.zmb2.domain.person.profiles;

import dev.zmb2.domain.person.Person;
import dev.zmb2.domain.person.Skill;
import dev.zmb2.domain.person.enums.SkillType;
import dev.zmb2.domain.person.skills.ProfessionModifier;
import dev.zmb2.domain.person.skills.SkillModifier;
import jakarta.persistence.ElementCollection;
import jakarta.persistence.Embeddable;
import lombok.Getter;
import lombok.Setter;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@Embeddable
@Getter
@Setter
public class SkillsProfile {
    @ElementCollection
    private Map<SkillType, Skill> skills = new HashMap<>();

    public void addXp(SkillType type, int amount) {
        skills.putIfAbsent(type, new Skill());
        skills.get(type).addXp(amount);
    }

    public void generateSkills(Person person) {
        List<SkillModifier> modifiers = new ArrayList<>();
        modifiers.add(new ProfessionModifier());
        
        for (SkillModifier modifier : modifiers) {
            modifier.apply(person, this.skills);
        }
    }

    @Override
    public String toString() {
        return "SkillsProfile{" +
                "skills=" + skills +
                '}';
    }
}
