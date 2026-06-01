package dev.zmb2.domain.person.skills;

import dev.zmb2.domain.person.Person;
import dev.zmb2.domain.person.Skill;
import dev.zmb2.domain.person.enums.Profession;
import dev.zmb2.domain.person.enums.SkillType;

import java.util.Map;
import java.util.Random;

public class IdentityModifier implements SkillModifier {
    @Override
    public void apply(Person person, Map<SkillType, Skill> currentSkills) {
        Profession profession = person.getIdentity().getBackgroundProfile().getProfession();
        int age = person.getIdentity().getAge();
        int height = person.getBody().getHeightCm();
        double weight = person.getBody().getWeightKg();

        double ageMultiplier = age < 20 ? 0.8 : (age < 40 ? 1.0 : (age < 60 ? 1.2 : 1.1));
        
        double heightMultiplier = height > 180 ? 1.1 : (height < 160 ? 0.9 : 1.0);
        double weightMultiplier = weight > 85 ? 1.1 : (weight < 60 ? 0.9 : 1.0);
        
        double professionMultiplier = profession == Profession.NONE ? 0.5 : 1.0;

        Random random = new Random();

        switch (profession) {
            case DOCTOR:
                addSkillLevel(currentSkills, SkillType.MEDICAL, 5, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case NURSE:
                addSkillLevel(currentSkills, SkillType.MEDICAL, 3, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case SOLDIER:
                addSkillLevel(currentSkills, SkillType.FIREARMS, 4, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.ATHLETICS, 3, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.MELEE, 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.SPRINTING, 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.STEALTH, 1, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case POLICE_OFFICER:
                addSkillLevel(currentSkills, SkillType.FIREARMS, 3, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.ATHLETICS, 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.MELEE, 1, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.DRIVING, 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.SPRINTING, 1, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case SECURITY_GUARD:
                addSkillLevel(currentSkills, SkillType.MELEE, 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.ATHLETICS, 1, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.STEALTH, 1, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case CONSTRUCTION_WORKER:
                addSkillLevel(currentSkills, SkillType.ATHLETICS, 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.MELEE, 1, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.CARPENTRY, 3, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.METALWORKING, 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case WAREHOUSE_WORKER:
                addSkillLevel(currentSkills, SkillType.ATHLETICS, 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.MELEE, 1, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case FARMER:
                addSkillLevel(currentSkills, SkillType.ATHLETICS, 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.MELEE, 1, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.FARMING, 4, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.FORAGING, 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.TRAPPING, 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case MECHANIC:
                addSkillLevel(currentSkills, SkillType.MECHANICS, 4, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.METALWORKING, 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.DRIVING, 1, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case ELECTRICIAN:
                addSkillLevel(currentSkills, SkillType.ELECTRONICS, 4, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case DRIVER:
                addSkillLevel(currentSkills, SkillType.DRIVING, 4, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.MECHANICS, 1, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case COOK:
            case FAST_FOOD_WORKER:
                addSkillLevel(currentSkills, SkillType.COOKING, profession == Profession.COOK ? 4 : 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case TEACHER:
                addSkillLevel(currentSkills, SkillType.TEACHING, 4, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.LEADERSHIP, 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case ENGINEER:
                addSkillLevel(currentSkills, SkillType.ELECTRONICS, 3, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.MECHANICS, 3, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.METALWORKING, 1, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case CASHIER:
            case RETAIL_WORKER:
                addSkillLevel(currentSkills, SkillType.NEGOTIATION, 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case OFFICE_WORKER:
                addSkillLevel(currentSkills, SkillType.LEADERSHIP, 1, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case CLEANER:
                addSkillLevel(currentSkills, SkillType.SCAVENGING, 2, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case STUDENT:
                addSkillLevel(currentSkills, SkillType.ATHLETICS, 1, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            case BABYSITTER:
                addSkillLevel(currentSkills, SkillType.MEDICAL, 1, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                addSkillLevel(currentSkills, SkillType.TEACHING, 1, ageMultiplier, heightMultiplier, weightMultiplier, professionMultiplier, random);
                break;
            default:
                break;
        }
    }

    private void addSkillLevel(Map<SkillType, Skill> skills, SkillType type, int baseMaxLevel, 
                               double ageMult, double heightMult, double weightMult, 
                               double profMult, Random random) {
        
        Skill skill = skills.computeIfAbsent(type, k -> new Skill());

        int randomBase = random.nextInt(baseMaxLevel) + 1;
        
        double totalMultiplier = ageMult * profMult;
        
        if (type == SkillType.ATHLETICS || type == SkillType.MELEE || type == SkillType.SPRINTING) {
            totalMultiplier *= (heightMult * weightMult);
        }

        int finalLevel = (int) Math.round(randomBase * totalMultiplier);
        
        finalLevel = Math.max(1, finalLevel);

        skill.setLevel(skill.getLevel() + finalLevel);
    }
}
