package dev.zmb2.repository;

import dev.zmb2.config.DatabaseManager;
import dev.zmb2.domain.person.CountryCode;
import dev.zmb2.domain.world.CountryDemographics;
import lombok.AllArgsConstructor;
import org.springframework.stereotype.Repository;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;

@Repository
@AllArgsConstructor
public class CountryDemographicsRepository {
    private static final String DB_URL = "jdbc:sqlite:data/world_data.sqlite";

    private final DatabaseManager databaseManager;

    public CountryDemographics getCountryDemographics(String countryCode) {
        try (Connection connection = databaseManager.getConnection(DB_URL);
             PreparedStatement pst = connection.prepareStatement("SELECT * FROM country_demographics WHERE country_code = ?")) {

            pst.setString(1, countryCode);

            try (ResultSet rs = pst.executeQuery()) {
                if (rs.next()) {
                    return new CountryDemographics(
                            new CountryCode(rs.getString("country_code")),
                            rs.getInt("population"),
                            rs.getDouble("median_age"),
                            rs.getDouble("life_expectancy_male"),
                            rs.getDouble("life_expectancy_female"),
                            rs.getDouble("avg_height_male_cm"),
                            rs.getDouble("avg_height_female_cm"),
                            rs.getDouble("avg_weight_male_kg"),
                            rs.getDouble("avg_weight_female_kg"),
                            rs.getDouble("urban_population_pct"),
                            rs.getDouble("birth_rate"),
                            rs.getDouble("death_rate")
                    );
                }
            }
        } catch (SQLException e) {
            throw new RuntimeException("Error fetching country demographics", e);
        }
        
        return null;
    }
}
