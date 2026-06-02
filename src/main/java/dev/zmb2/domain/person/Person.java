package dev.zmb2.domain.person;

import dev.zmb2.domain.core.BaseEntity;
import dev.zmb2.domain.person.anatomy.Body;
import dev.zmb2.domain.person.anatomy.Brain;
import dev.zmb2.domain.person.anatomy.ImmuneSystem;
import dev.zmb2.domain.person.anatomy.NervousSystem;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.AccessLevel;

@Entity
@Getter
@NoArgsConstructor(access = AccessLevel.PROTECTED)
public class Person extends BaseEntity {
    @OneToOne(cascade = CascadeType.ALL)
    @JoinColumn(name = "brain_id")
    private Brain brain;

    @OneToOne(cascade = CascadeType.ALL)
    @JoinColumn(name = "body_id")
    private Body body;

    @OneToOne(cascade = CascadeType.ALL)
    @JoinColumn(name = "nervous_system_id")
    private NervousSystem nervousSystem = new NervousSystem();

    @OneToOne(cascade = CascadeType.ALL)
    @JoinColumn(name = "immune_system_id")
    private ImmuneSystem immuneSystem = new ImmuneSystem();

    @OneToOne(cascade = CascadeType.ALL)
    @JoinColumn(name = "identity_id")
    private Identity identity;

    public Person(Identity identity, Body body, Brain brain) {
        this.identity = identity;
        this.body = body;
        this.brain = brain;
    }
}
