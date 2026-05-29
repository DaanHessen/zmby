package dev.zmb2.repository;

import dev.zmb2.config.DatabaseManager;
import dev.zmb2.domain.person.CountryCode;
import dev.zmb2.domain.person.NameProvider;
import dev.zmb2.domain.person.enums.GenderType;
import lombok.AllArgsConstructor;
import org.springframework.stereotype.Repository;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.ArrayList;
import java.util.List;

@Repository
@AllArgsConstructor
public class NameRepository implements NameProvider {
    private final DatabaseManager databaseManager;
    private static final String DB_URL = "jdbc:sqlite:data/names.sqlite";

    @Override
    public List<String> getFirstNames(CountryCode countryCode, GenderType gender) {
        List<String> names = new ArrayList<>();
        String sql = "SELECT name FROM first_names WHERE country_code = ? AND gender = ?";
        try (Connection connection = databaseManager.getConnection(DB_URL);
             PreparedStatement pst = connection.prepareStatement(sql)) {

            pst.setString(1, countryCode.value());
            pst.setString(2, gender.name());

            try (ResultSet rs = pst.executeQuery()) {
                while (rs.next()) {
                    names.add(rs.getString("name"));
                }
            }
            return names;
        } catch (SQLException e) {
            throw new RuntimeException("Error fetching first names", e);
        }
    }

    @Override
    public List<String> getMiddleNames(CountryCode countryCode, GenderType gender) {
        List<String> names = new ArrayList<>();
        String sql = "SELECT name FROM middle_names WHERE country_code = ? AND gender = ?";
        try (Connection connection = databaseManager.getConnection(DB_URL);
             PreparedStatement pst = connection.prepareStatement(sql)) {

            pst.setString(1, countryCode.value());
            pst.setString(2, gender.name());

            try (ResultSet rs = pst.executeQuery()) {
                while (rs.next()) {
                    names.add(rs.getString("name"));
                }
            }
            return names;
        } catch (SQLException e) {
            throw new RuntimeException("Error fetching middle names", e);
        }
    }

    @Override
    public List<String> getLastNames(CountryCode countryCode) {
        List<String> names = new ArrayList<>();
        String sql = "SELECT name FROM last_names WHERE country_code = ?";
        try (Connection connection = databaseManager.getConnection(DB_URL);
             PreparedStatement pst = connection.prepareStatement(sql)) {

            pst.setString(1, countryCode.value());

            try (ResultSet rs = pst.executeQuery()) {
                while (rs.next()) {
                    names.add(rs.getString("name"));
                }
            }
            return names;
        } catch (SQLException e) {
            throw new RuntimeException("Error fetching last names", e);
        }
    }
}

