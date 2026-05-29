package dev.zmb2;

import dev.zmb2.config.GameTime;
import dev.zmb2.domain.person.Person;
import dev.zmb2.service.person.PersonFactory;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.ConfigurableApplicationContext;

@SpringBootApplication
public class Zmb2Application {
    public static void main(String[] args) {
        ConfigurableApplicationContext context = SpringApplication.run(Zmb2Application.class, args);
        PersonFactory personFactory = context.getBean(PersonFactory.class);
        GameTime gameTime = context.getBean(GameTime.class);
        
        int amount = 250;
        System.out.println("\n=== Generating " + amount + " People from Main Application ===");
        for (int i = 1; i <= amount; i++) {
            Person person = personFactory.createPerson();
            System.out.println();
            System.out.println("=== " + gameTime.getDay() + "/" + gameTime.getMonth() + "/" + gameTime.getYear() + " ===");
            System.out.println("=== Generated Person " + i + ": ===");
            String middle = person.getIdentity().getMiddlename();
            String fullName = person.getIdentity().getFirstname() + (middle != null && !middle.isEmpty() ? " " + middle : "") + " " + person.getIdentity().getSurname();
            System.out.println("Name: " + fullName);
            System.out.println("Nationality: " + person.getIdentity().getNationality());
            System.out.println("Background Profile (pre outbreak): " + person.getIdentity().getBackgroundProfile());
            System.out.println("Birthdate: " + person.getIdentity().getBirthdate());
            System.out.println("Age: " + person.getIdentity().getAge());
            System.out.println("Gender: " + person.getIdentity().getGender());
            System.out.println("Height: " + person.getBody().getHeightCm() + " cm");
            System.out.println("Weight: " + person.getBody().getWeightKg() + " kg");
            System.out.println("Blood Type: " + person.getBody().getBloodType());
            System.out.println("Skills Profile: " + person.getIdentity().getSkills());
            System.out.println("Hobbies: " + person.getIdentity().getHobbies());
            System.out.println("=================================");
        }
        System.out.println("===================================================\n");
        
        context.close();
    }
}
