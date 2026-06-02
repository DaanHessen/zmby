package dev.zmb2.domain.world;

import dev.zmb2.domain.person.CountryCode;
import lombok.AllArgsConstructor;
import lombok.Getter;
import lombok.NoArgsConstructor;

@Getter
@NoArgsConstructor
@AllArgsConstructor
public class CountryDemographics {
    private CountryCode countryCode;
    private int population;
    private double medianAge;
    private double lifeExpectancyMale;
    private double lifeExpectancyFemale;
    private double averageHeightCmMale;
    private double averageHeightCmFemale;
    private double averageWeightKgMale;
    private double averageWeightKgFemale;
    private double urbanPopulationPct;
    private double birthRate;
    private double deathRate;
}
