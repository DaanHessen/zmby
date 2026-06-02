package dev.zmb2.domain.person.skills;

import dev.zmb2.domain.person.Identity;
import dev.zmb2.domain.person.Person;
import dev.zmb2.domain.person.Skill;
import dev.zmb2.domain.person.anatomy.Body;
import dev.zmb2.domain.person.anatomy.Brain;
import dev.zmb2.domain.person.enums.Profession;
import dev.zmb2.domain.person.enums.SkillType;

import java.util.Map;
import java.util.Random;

public class IdentityModifier implements SkillModifier {
    @Override
    public void apply(Map<SkillType, Skill> currentSkills, Identity identity, Body body, Brain brain) {
        int age = identity.getAge();
        int height = body.getHeightCm();
        double weight = body.getWeightKg();
        Profession profession = identity.getBackgroundProfile().getProfession();

        if (profession == null) { return; }

        double ageModifier = age < 20 ? -0.5 : (age < 40 ? 0.0 : (age < 60 ? 1.0 : 0.5));
        double heightModifier = height > 180 ? 0.5 : (height < 160 ? -0.5 : 0.0);
        double weightModifier = weight > 85 ? 0.5 : (weight < 60 ? -0.5 : 0.0);
        double professionModifier = profession == Profession.NONE ? -1.0 : 0.0;

        Random random = new Random();

        switch (profession) {
            case DOCTOR:
                addSkillLevel(currentSkills, SkillType.MEDICAL, 5, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case NURSE:
                addSkillLevel(currentSkills, SkillType.MEDICAL, 3, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case SOLDIER:
                addSkillLevel(currentSkills, SkillType.FIREARMS, 4, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.ATHLETICS, 3, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.MELEE, 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.SPRINTING, 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.STEALTH, 1, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case POLICE_OFFICER:
                addSkillLevel(currentSkills, SkillType.FIREARMS, 3, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.ATHLETICS, 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.MELEE, 1, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.DRIVING, 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.SPRINTING, 1, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case SECURITY_GUARD:
                addSkillLevel(currentSkills, SkillType.MELEE, 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.ATHLETICS, 1, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.STEALTH, 1, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case CONSTRUCTION_WORKER:
                addSkillLevel(currentSkills, SkillType.ATHLETICS, 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.MELEE, 1, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.CARPENTRY, 3, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.METALWORKING, 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case WAREHOUSE_WORKER:
                addSkillLevel(currentSkills, SkillType.ATHLETICS, 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.MELEE, 1, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case FARMER:
                addSkillLevel(currentSkills, SkillType.ATHLETICS, 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.MELEE, 1, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.FARMING, 4, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.FORAGING, 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.TRAPPING, 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case MECHANIC:
                addSkillLevel(currentSkills, SkillType.MECHANICS, 4, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.METALWORKING, 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.DRIVING, 1, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case ELECTRICIAN:
                addSkillLevel(currentSkills, SkillType.ELECTRONICS, 4, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case DRIVER:
                addSkillLevel(currentSkills, SkillType.DRIVING, 4, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.MECHANICS, 1, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case COOK:
            case FAST_FOOD_WORKER:
                addSkillLevel(currentSkills, SkillType.COOKING, profession == Profession.COOK ? 4 : 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case TEACHER:
                addSkillLevel(currentSkills, SkillType.TEACHING, 4, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.LEADERSHIP, 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case ENGINEER:
                addSkillLevel(currentSkills, SkillType.ELECTRONICS, 3, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.MECHANICS, 3, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.METALWORKING, 1, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case CASHIER:
            case RETAIL_WORKER:
                addSkillLevel(currentSkills, SkillType.NEGOTIATION, 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case OFFICE_WORKER:
                addSkillLevel(currentSkills, SkillType.LEADERSHIP, 1, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case CLEANER:
                addSkillLevel(currentSkills, SkillType.SCAVENGING, 2, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case STUDENT:
                addSkillLevel(currentSkills, SkillType.ATHLETICS, 1, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            case BABYSITTER:
                addSkillLevel(currentSkills, SkillType.MEDICAL, 1, ageModifier, heightModifier, weightModifier, professionModifier, random);
                addSkillLevel(currentSkills, SkillType.TEACHING, 1, ageModifier, heightModifier, weightModifier, professionModifier, random);
                break;
            default:
                break;
        }
    }

    private void addSkillLevel(Map<SkillType, Skill> skills, SkillType type, int baseMaxLevel, 
                               double ageModifier, double heightModifier, double weightModifier, 
                               double profModifier, Random random) {
        
        Skill skill = skills.computeIfAbsent(type, k -> new Skill());

        int randomBase = random.nextInt(baseMaxLevel) + 1;
        
        double currentHeightMod = 0.0;
        double currentWeightMod = 0.0;

        switch (type) {
            case ATHLETICS:
            case MELEE:
            case SPRINTING:
            case CARPENTRY:
            case METALWORKING:
            case FARMING:
            case SCAVENGING:
            case FORAGING:
                currentHeightMod = heightModifier;
                currentWeightMod = weightModifier;
                break;
            case STEALTH:
                currentHeightMod = -heightModifier;
                currentWeightMod = -weightModifier;
                break;
            default:
                break;
        }

        double totalModifier = ageModifier + currentHeightMod + currentWeightMod + profModifier;

        double finalLevelDouble = calculateModifier(totalModifier, randomBase);
        
        int finalLevel = (int) Math.round(finalLevelDouble);
        finalLevel = Math.max(1, finalLevel);

        skill.setLevel(skill.getLevel() + finalLevel);
    }
}
