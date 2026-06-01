package dev.zmb2.domain.person;

import dev.zmb2.config.GameTime;

import dev.zmb2.domain.core.BaseEntity;
import dev.zmb2.domain.person.enums.*;
import dev.zmb2.domain.person.profiles.SkillsProfile;
import dev.zmb2.repository.NameProvider;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

import java.time.LocalDateTime;
import java.util.*;
import java.util.Date;

@Entity
@Getter
@Setter
public class Identity extends BaseEntity {
    private String firstname;
    private String middlename;
    private String surname;
    private Date birthdate;
    private int age;

    @Embedded
    private CountryCode nationality;

//    private UUID fatherId;
//    private UUID motherId;

    @Enumerated(EnumType.STRING)
    private GenderType gender;

    @Embedded
    private BackgroundProfile backgroundProfile;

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