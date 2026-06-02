package dev.zmb2.domain.person;

import jakarta.persistence.AttributeOverride;
import jakarta.persistence.Column;
import jakarta.persistence.Embeddable;
import lombok.AllArgsConstructor;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

@Embeddable
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
public class Nationality {
    @AttributeOverride(name = "value", column = @Column(name = "current_country_code"))
    private CountryCode currentCountry;
    @AttributeOverride(name = "value", column = @Column(name = "resident_country_code"))
    private CountryCode residentCountry;
    @AttributeOverride(name = "value", column = @Column(name = "citizenship_code"))
    private CountryCode citizenship;
    @AttributeOverride(name = "value", column = @Column(name = "birth_country_code"))
    private CountryCode birthCountry;
    @AttributeOverride(name = "value", column = @Column(name = "cultural_origin_code"))
    private CountryCode culturalOrigin;

    @Override
    public String toString() {
        return "Current Country: " + currentCountry +
                ", Resident Country: " + residentCountry +
                ", Citizenship: " + citizenship +
                ", Birth Country: " + birthCountry +
                ", Cultural Origin: " + culturalOrigin;
    }
}

// currentCountry: where they are right now
// residentCountry: where they normally live
// citizenship: their legal nationality
// birthCountry: where they were born
// culturalOrigin: their cultural background