package dev.zmb2.domain.person.enums;

import java.util.Arrays;
import java.util.List;

public enum Profession {
    NONE(0, 200),

    STUDENT(5, 25),
    BABYSITTER(12, 25),
    FAST_FOOD_WORKER(13, 70),
    CASHIER(15, 75),
    RETAIL_WORKER(16, 75),
    CLEANER(16, 80),
    COOK(16, 75),
    WAREHOUSE_WORKER(16, 70),
    DRIVER(18, 75),
    OFFICE_WORKER(18, 75),
    CONSTRUCTION_WORKER(18, 70),
    FARMER(14, 90),
    MECHANIC(18, 75),
    ELECTRICIAN(18, 75),
    TEACHER(21, 75),
    NURSE(21, 75),
    SECURITY_GUARD(18, 70),

    ENGINEER(22, 75),
    DOCTOR(25, 75),
    POLICE_OFFICER(21, 65),
    SOLDIER(18, 55);

    private final int minAge;
    private final int maxAge;

    Profession(int minAge, int maxAge) {
        this.minAge = minAge;
        this.maxAge = maxAge;
    }

    public boolean isValidForAge(int age) {
        return age >= minAge && age <= maxAge;
    }

    public static List<Profession> getWorkingProfessions(int age) {
        return Arrays.stream(values())
                .filter(profession -> profession != NONE && profession != STUDENT)
                .filter(profession -> profession.isValidForAge(age))
                .toList();
    }

    public static List<Profession> getTeenProfessions(int age) {
        return Arrays.stream(values())
                .filter(profession -> profession != NONE && profession != STUDENT)
                .filter(profession -> profession.isValidForAge(age))
                .toList();
    }

    public static List<Profession> getElderlyProfessions() {
        return Arrays.stream(values())
                .filter(profession -> profession != NONE && profession != STUDENT)
                .filter(profession -> profession.isValidForAge(45))
                .toList();
    }
}