package dev.zmb2.domain.person;

import dev.zmb2.domain.core.BaseEntity;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import lombok.Getter;
import lombok.Setter;

@Entity
@Getter
@Setter
public class Memory extends BaseEntity {
    private String eventType;
    private String targetName;
    private long tickTimestamp;
    private int intensity;
    private boolean permanent;

    @Column(length = 1000)
    private String text;
    private boolean isTraumatic;
    private int durationTicks;
    private boolean isStateBased;
    
    public void tick() {
        if (!permanent && !isStateBased && durationTicks > 0) {
            durationTicks--;
            if (durationTicks <= 0) {
                this.delete();
            }
        }
    }

    public void delete() {
        if (this.permanent) { return; }

        super.setDeleted(true);
    }
}
