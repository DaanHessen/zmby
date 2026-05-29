package dev.zmb2.domain.person;

import dev.zmb2.domain.core.BaseEntity;
import dev.zmb2.domain.person.enums.GenderType;
import dev.zmb2.domain.person.enums.HobbyType;
import dev.zmb2.domain.person.enums.OccupationType;
import dev.zmb2.domain.person.enums.TraitType;
import dev.zmb2.domain.person.profiles.SkillsProfile;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

@Entity
@Getter
@Setter
public class Identity extends BaseEntity {
    private String firstname;
    private int age;
    private String surname;
    private UUID fatherId;
    private UUID motherId;

    @Enumerated(EnumType.STRING)
    private GenderType gender;

    @Enumerated(EnumType.STRING)
    private OccupationType occupation;

    @Embedded
    private SkillsProfile skills = new SkillsProfile();

    @ElementCollection(targetClass = TraitType.class)
    @Enumerated(EnumType.STRING)
    @CollectionTable(name = "identity_traits", joinColumns = @JoinColumn(name = "identity_id"))
    private List<TraitType> traits = new ArrayList<>();

    @ElementCollection(targetClass = HobbyType.class)
    @Enumerated(EnumType.STRING)
    @CollectionTable(name = "identity_hobbies", joinColumns = @JoinColumn(name = "identity_id"))
    private List<HobbyType> hobbies = new ArrayList<>();
}
