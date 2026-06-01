package dev.zmb2.repository;

import dev.zmb2.config.DatabaseManager;
import lombok.AllArgsConstructor;
import org.springframework.stereotype.Repository;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.util.HashMap;
import java.util.Map;

@Repository
@AllArgsConstructor
public class CountryCodeRepository {
    private static final String DB_URL = "jdbc:sqlite:data/world_data.sqlite";

    private final DatabaseManager databaseManager;

    public Map<String, Double> getNationalityDistribution(String countryCode) {
        Map<String, Double> distribution = new HashMap<>();
        try (Connection connection = databaseManager.getConnection(DB_URL);
             PreparedStatement pst = connection.prepareStatement("SELECT nationality_code, probability FROM nationality_distribution WHERE country_code = ?")) {

            pst.setString(1, countryCode);

            try (ResultSet rs = pst.executeQuery()) {
                while (rs.next()) {
                    distribution.put(rs.getString("nationality_code"), rs.getDouble("probability"));
                }
            }
            return distribution;

        } catch (Exception e) {
            System.err.println("Warning: nationality_distribution table missing or error. Using 100% default distribution for " + countryCode);
            distribution.put(countryCode, 1.0);
            return distribution;
        }
    }
}
