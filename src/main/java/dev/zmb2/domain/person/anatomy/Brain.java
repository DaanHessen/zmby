package dev.zmb2.domain.person.anatomy;

import dev.zmb2.domain.core.BaseEntity;
import dev.zmb2.domain.person.Memory;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.NoArgsConstructor;
import java.util.ArrayList;
import java.util.List;

@Entity
@Getter
@NoArgsConstructor
public class Brain extends BaseEntity {

//    @Embedded
//    private KnowledgeProfile knowledge = new KnowledgeProfile();

//    @OneToMany(cascade = CascadeType.ALL, orphanRemoval = true)
//    @JoinColumn(name = "brain_id")
//    private List<Memory> coreMemories = new ArrayList<>();
//
//    @OneToMany(cascade = CascadeType.ALL, orphanRemoval = true)
//    @JoinColumn(name = "brain_id")
//    private List<Memory> longTermMemories = new ArrayList<>();
//
//    @OneToMany(cascade = CascadeType.ALL, orphanRemoval = true)
//    @JoinColumn(name = "brain_id")
//    private List<Memory> shortTermMemories = new ArrayList<>();

    /*
    a brain controls:
    - knowledge (KnowledgeProfile)
    - thoughts (not for mvp)
    - memories (coreMemories, longTermMemories, shortTermMemories)
     */
}
