package dev.zmb2.repository;

import dev.zmb2.domain.person.CountryCode;
import dev.zmb2.domain.person.Nationality;

public interface NationalityProvider {
    CountryCode findRandomNationalityByCountryCode(CountryCode code);
    CountryCode findRandomVisitorByCountryCode(CountryCode code);
}
