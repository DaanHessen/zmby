package dev.zmb2.config;

import org.springframework.context.annotation.Configuration;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;

@Configuration
public class DatabaseManager {

    public Connection getConnection(String dbUrl) throws SQLException {
        return getConnection(dbUrl, null, null);
    }

    public Connection getConnection(String dbUrl, String user, String password) throws SQLException {
        if (dbUrl.startsWith("jdbc:sqlite:")) {
            try {
                Class.forName("org.sqlite.JDBC");
            } catch (ClassNotFoundException e) {
                throw new SQLException("SQLite JDBC Driver not found on classpath", e);
            }
        } else if (dbUrl.startsWith("jdbc:postgresql:")) {
            try {
                Class.forName("org.postgresql.Driver");
            } catch (ClassNotFoundException e) {
                throw new SQLException("PostgreSQL JDBC Driver not found on classpath", e);
            }
        }

        if (user != null && password != null) {
            return DriverManager.getConnection(dbUrl, user, password);
        }
        return DriverManager.getConnection(dbUrl);
    }
}
