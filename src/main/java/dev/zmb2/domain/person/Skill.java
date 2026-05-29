package dev.zmb2.domain.person;

import dev.zmb2.domain.person.enums.SkillType;
import jakarta.persistence.Embeddable;
import lombok.AllArgsConstructor;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

import java.util.List;

@Embeddable
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
public class Skill {
    private int level = 0;
    private int currentXp = 0;
    private int xpToNextLevel = 100;

    // TODO: Implement skill level-up logic with real XP scaling
    public void addXp(int amount) {
        this.currentXp += amount;
        while (this.currentXp >= this.xpToNextLevel) {
            this.level++;
            this.currentXp -= this.xpToNextLevel;
            this.xpToNextLevel += 50;
        }
    }

    @Override
    public String toString() {
        return "Skill{" +
                "level=" + level +
                ", currentXp=" + currentXp +
                ", xpToNextLevel=" + xpToNextLevel +
                '}';
    }
}
