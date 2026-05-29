package dev.zmb2.domain.person;

import dev.zmb2.domain.core.BaseEntity;
import dev.zmb2.domain.person.anatomy.Body;
import dev.zmb2.domain.person.anatomy.Brain;
import dev.zmb2.domain.person.anatomy.ImmuneSystem;
import dev.zmb2.domain.person.anatomy.NervousSystem;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;

@Entity
@Getter
@Setter
public class Person extends BaseEntity {
    @OneToOne(cascade = CascadeType.ALL)
    @JoinColumn(name = "brain_id")
    private Brain brain = new Brain();

    @OneToOne(cascade = CascadeType.ALL)
    @JoinColumn(name = "body_id")
    private Body body = new Body();

    @OneToOne(cascade = CascadeType.ALL)
    @JoinColumn(name = "nervous_system_id")
    private NervousSystem nervousSystem = new NervousSystem();

    @OneToOne(cascade = CascadeType.ALL)
    @JoinColumn(name = "immune_system_id")
    private ImmuneSystem immuneSystem = new ImmuneSystem();

    @OneToOne(cascade = CascadeType.ALL)
    @JoinColumn(name = "identity_id")
    private Identity identity = new Identity();
}
