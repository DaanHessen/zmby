import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.ResultSet;
import java.sql.Statement;

public class RunSql {
    public static void main(String[] args) throws Exception {
        String url = "jdbc:sqlite:data/world_data.sqlite";
        try (Connection conn = DriverManager.getConnection(url);
             Statement stmt = conn.createStatement();
             ResultSet rs = stmt.executeQuery("SELECT sql FROM sqlite_master WHERE type='table' AND name='identity_skills'")) {
            if (rs.next()) {
                System.out.println(rs.getString("sql"));
            }
        }
    }
}
