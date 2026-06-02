package dev.zmb2.domain.person.enums;

import lombok.AllArgsConstructor;
import lombok.Getter;

@Getter
@AllArgsConstructor
public enum AgeGroup {
    INFANT(0, 4),
    CHILD(5, 12),
    TEEN(13, 17),
    YOUNG_ADULT(18, 29),
    ADULT(30, 44),
    MIDDLE_AGED(45, 64),
    SENIOR(65, 79),
    ELDERLY(80, 105);

    private final int minAge;
    private final int maxAge;
}