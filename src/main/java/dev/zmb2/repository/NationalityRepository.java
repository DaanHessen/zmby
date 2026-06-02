package dev.zmb2.repository;

import dev.zmb2.config.DatabaseManager;
import dev.zmb2.domain.person.CountryCode;
import lombok.AllArgsConstructor;
import org.springframework.stereotype.Repository;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.HashMap;
import java.util.Map;

@Repository
@AllArgsConstructor
public class NationalityRepository implements NationalityProvider {
    private final DatabaseManager databaseManager;
    private static final String DB_URL = "jdbc:sqlite:data/world_data.sqlite";

    public CountryCode findRandomNationalityByCountryCode(CountryCode code) {
        Map<String, Double> probabilities = new HashMap<>();

        try (Connection connection = databaseManager.getConnection(DB_URL);
             PreparedStatement pst = connection.prepareStatement("SELECT nationality_code, probability FROM nationality_distribution WHERE country_code = ?")) {

            pst.setString(1, code.toString());

            try (ResultSet rs = pst.executeQuery()) {
                while (rs.next()) {
                    probabilities.put(rs.getString("nationality_code"), rs.getDouble("probability"));
                }
            }

            double roll = Math.random();
            for (Map.Entry<String, Double> entry : probabilities.entrySet()) {
                roll -= entry.getValue();
                if (roll <= 0) return new CountryCode(entry.getKey());
            }
            return code;
        } catch (SQLException e) {
            throw new RuntimeException("Error fetching nationality", e);
        }
    }

    public CountryCode findRandomVisitorByCountryCode(CountryCode code) {
        Map<String, Double> probabilities = new HashMap<>();

        try (Connection connection = databaseManager.getConnection(DB_URL);
             PreparedStatement pst = connection.prepareStatement("SELECT origin_country_code, probability FROM visitor_distribution WHERE destination_country_code = ?")) {

            pst.setString(1, code.toString());

            try (ResultSet rs = pst.executeQuery()) {
                while (rs.next()) {
                    probabilities.put(rs.getString("origin_country_code"), rs.getDouble("probability"));
                }
            }

            double roll = Math.random();
            for (Map.Entry<String, Double> entry : probabilities.entrySet()) {
                roll -= entry.getValue();
                if (roll <= 0) return new CountryCode(entry.getKey());
            }
            return code;
        } catch (SQLException e) {
            throw new RuntimeException("Error fetching visitor", e);
        }
    }
}
