package dev.zmb2.domain.person;

import dev.zmb2.domain.person.enums.EmploymentStatus;
import dev.zmb2.domain.person.enums.Profession;
import jakarta.persistence.Embeddable;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import lombok.AccessLevel;
import lombok.AllArgsConstructor;
import lombok.NoArgsConstructor;
import lombok.Value;

@Embeddable
@Value
@NoArgsConstructor(force = true, access = AccessLevel.PROTECTED)
@AllArgsConstructor
public class BackgroundProfile {
    @Enumerated(EnumType.ORDINAL)
    EmploymentStatus employmentStatus;
    
    @Enumerated(EnumType.STRING)
    Profession profession;
}
