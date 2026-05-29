package dev.zmb2.domain.person;

import jakarta.persistence.Column;
import jakarta.persistence.Embeddable;

@Embeddable
public class CountryCode {

    @Column(name = "nationality_code", length = 2, nullable = false)
    private String value;

    protected CountryCode() {
    }

    public CountryCode(String value) {
        if (value == null || !value.matches("[A-Z]{2}")) {
            throw new IllegalArgumentException("Country code must be ISO-3166 alpha-2");
        }
        this.value = value;
    }

    public String value() {
        return value;
    }

    @Override
    public String toString() {
        return value;
    }
}
