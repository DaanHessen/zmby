package dev.zmb2.config;

// for SQLITE

import org.springframework.context.annotation.Configuration;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;

@Configuration
public class DatabaseManager {
    public Connection getConnection(String DB_URL) throws SQLException {
        try {
            Class.forName("org.sqlite.JDBC");
        } catch (ClassNotFoundException e) {
            throw new SQLException("SQLite JDBC Driver not found on classpath", e);
        }
        return DriverManager.getConnection(DB_URL);
    }
}
