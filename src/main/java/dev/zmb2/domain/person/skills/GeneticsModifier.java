package dev.zmb2.domain.person.skills;

import dev.zmb2.domain.person.CountryCode;
import dev.zmb2.domain.person.Identity;
import dev.zmb2.domain.person.Skill;
import dev.zmb2.domain.person.anatomy.Body;
import dev.zmb2.domain.person.anatomy.Brain;
import dev.zmb2.domain.person.enums.Profession;
import dev.zmb2.domain.person.enums.SkillType;
import dev.zmb2.domain.world.CountryDemographics;

import java.util.Map;
import java.util.Random;

public class GeneticsModifier implements SkillModifier {
    private static final int MAX_RANDOM_MODIFIERS = 5;
    private static final int GENETIC_BASE_MAX_LEVEL = 10;

    @Override
    public void apply(Map<SkillType, Skill> currentSkills, Identity identity, Body body, Brain brain) {
        int height = body.getHeightCm();
        double weight = body.getWeightKg();

        double heightModifier = height > 180 ? 0.5 : (height < 160 ? -0.5 : 0.0);
        double weightModifier = weight > 85 ? 0.5 : (weight < 60 ? -0.5 : 0.0);

        Random random = new Random();

        int randomModifierCount = random.nextInt(MAX_RANDOM_MODIFIERS) + 1;

        for (int i = 0; i < randomModifierCount; i++) {
            SkillType type = SkillType.values()[random.nextInt(SkillType.values().length)];
            
            double totalModifier = 0.0;

            switch (type) {
                case ATHLETICS:
                case MELEE:
                case SPRINTING:
                case CARPENTRY:
                case METALWORKING:
                case FARMING:
                case SCAVENGING:
                case FORAGING:
                    totalModifier = heightModifier + weightModifier;
                    break;
                case STEALTH:
                    totalModifier = -heightModifier - weightModifier;
                    break;
                default:
                    totalModifier = 0.0;
                    break;
            }

            double finalLevelDouble = calculateModifier(totalModifier, GENETIC_BASE_MAX_LEVEL);
            int finalLevel = (int) Math.round(finalLevelDouble);
            finalLevel = Math.max(1, finalLevel);

            Skill skill = currentSkills.computeIfAbsent(type, k -> new Skill());
            skill.setLevel(skill.getLevel() + finalLevel);
        }
    }
}
