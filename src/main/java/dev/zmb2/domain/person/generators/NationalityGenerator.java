package dev.zmb2.domain.person.generators;

import dev.zmb2.domain.person.CountryCode;
import dev.zmb2.domain.person.Nationality;
import dev.zmb2.repository.CountryCodeRepository;
import dev.zmb2.repository.NationalityProvider;
import lombok.AllArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;

import java.util.Random;

@Service
@Slf4j
@AllArgsConstructor
public class NationalityGenerator {
    private static final int LOCAL_RESIDENT_PCT = 89;

    private final Random random = new Random();
    private final NationalityProvider nationalityProvider;

    public Nationality generate(CountryCode code) {
        CountryCode residentCountry;
        CountryCode birthCountry;
        CountryCode citizenship;
        CountryCode culturalOrigin;

        int roll = random.nextInt(0, 100);

        if (roll < LOCAL_RESIDENT_PCT) {
            residentCountry = code;

            CountryCode providedCountry = nationalityProvider.findRandomNationalityByCountryCode(code);

            if (providedCountry == null) {
                providedCountry = code;
            }

            culturalOrigin = providedCountry;
            birthCountry = providedCountry;

            if (providedCountry.equals(code)) {
                citizenship = code;
            } else {
                citizenship = random.nextInt(0, 100) < 50 ? code : providedCountry;
            }
        } else {
            CountryCode visitorCountry = nationalityProvider.findRandomVisitorByCountryCode(code);

            if (visitorCountry == null) {
                visitorCountry = code;
            }

            residentCountry = visitorCountry;
            birthCountry = visitorCountry;
            citizenship = visitorCountry;
            culturalOrigin = visitorCountry;
        }

        return new Nationality(
                code,
                residentCountry,
                birthCountry,
                citizenship,
                culturalOrigin
        );
    }
}
