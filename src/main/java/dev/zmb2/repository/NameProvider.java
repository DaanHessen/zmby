package dev.zmb2.repository;

import dev.zmb2.domain.person.CountryCode;
import dev.zmb2.domain.person.enums.GenderType;

import java.util.List;

public interface NameProvider {
    List<String> getFirstNames(CountryCode countryCode, GenderType gender);
    List<String> getMiddleNames(CountryCode countryCode, GenderType gender);
    List<String> getLastNames(CountryCode countryCode);
}