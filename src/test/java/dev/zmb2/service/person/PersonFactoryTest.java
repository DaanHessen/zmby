//package dev.zmb2.service.person;
//
//import dev.zmb2.domain.person.Person;
//import dev.zmb2.repository.CountryCodeRepository;
//import dev.zmb2.repository.PersonRepository;
//import dev.zmb2.repository.NameProvider;
//import org.junit.jupiter.api.BeforeEach;
//import org.junit.jupiter.api.DisplayName;
//import org.junit.jupiter.api.Test;
//import org.mockito.Mockito;
//
//import java.util.ArrayList;
//import java.util.List;
//import java.util.Map;
//
//import static org.junit.jupiter.api.Assertions.*;
//
//public class PersonFactoryTest {
//
//    private PersonFactory personFactory;
//
//    @BeforeEach
//    public void setUp() {
//        PersonRepository personRepository = Mockito.mock(PersonRepository.class);
//
//        Mockito.when(personRepository.save(Mockito.any(Person.class)))
//               .thenAnswer(invocation -> invocation.getArgument(0));
//
//        CountryCodeRepository countryCodeRepository = Mockito.mock(CountryCodeRepository.class);
//
//        Mockito.when(countryCodeRepository.getNationalityDistribution(Mockito.anyString()))
//               .thenReturn(Map.of("NL", 0.7, "DE", 0.2, "BE", 0.1));
//
//        NameProvider nameProvider = Mockito.mock(NameProvider.class);
//        Mockito.when(nameProvider.getFirstNames(Mockito.any(), Mockito.any())).thenReturn(List.of("John"));
//        Mockito.when(nameProvider.getMiddleNames(Mockito.any(), Mockito.any())).thenReturn(List.of("William"));
//        Mockito.when(nameProvider.getLastNames(Mockito.any())).thenReturn(List.of("Doe"));
//
//        dev.zmb2.domain.person.generators.IdentityGenerator identityGenerator = new dev.zmb2.domain.person.generators.IdentityGenerator();
//
//        personFactory = new PersonFactory(personRepository, countryCodeRepository, nameProvider, identityGenerator);
//    }
//
//    @Test
//    public void createPersonTest() {
//        Person person = personFactory.createPerson();
//
//        assertNotNull(person);
//        assertNotNull(person.getBody());
//        assertTrue(person.getBody().getHeightCm() > 0);
//        assertTrue(person.getIdentity().getAge() >= 0);
//        assertNotNull(person.getIdentity().getNationality());
//
//        System.out.println("=== Generated Person Profile ===");
//        String middle = person.getIdentity().getMiddlename();
//        String fullName = person.getIdentity().getFirstname() + (middle != null && !middle.isEmpty() ? " " + middle : "") + " " + person.getIdentity().getSurname();
//        System.out.println("Name: " + fullName);
//        System.out.println("Nationality: " + person.getIdentity().getNationality());
//        System.out.println("Age: " + person.getIdentity().getAge());
//        System.out.println("Gender: " + person.getIdentity().getGender());
//        System.out.println("Height: " + person.getBody().getHeightCm() + " cm");
//        System.out.println("Weight: " + person.getBody().getWeightKg() + " kg");
//        System.out.println("Blood Type: " + person.getBody().getBloodType());
//        System.out.println("=================================");
//    }
//
//    @Test
//    @DisplayName("temp to check if values are realistic")
//    public void generateAShitTonOfPeople() {
//        int amount = 250;
//        List<Person> people = new ArrayList<>();
//
//        for (int i = 0; i < amount; i++) {
//            Person person = personFactory.createPerson();
//            people.add(person);
//        }
//
//        int index = 0;
//
//        System.out.println("generating " + amount + " people");
//        for (Person person : people) {
//            index++;
//            System.out.println();
//            System.out.println("=== Generated Person " + index + ": ===");
//            String middle = person.getIdentity().getMiddlename();
//            String fullName = person.getIdentity().getFirstname() + (middle != null && !middle.isEmpty() ? " " + middle : "") + " " + person.getIdentity().getSurname();
//            System.out.println("Name: " + fullName);
//            System.out.println("Nationality: " + person.getIdentity().getNationality());
//            System.out.println("Age: " + person.getIdentity().getAge());
//            System.out.println("Gender: " + person.getIdentity().getGender());
//            System.out.println("Height: " + person.getBody().getHeightCm() + " cm");
//            System.out.println("Weight: " + person.getBody().getWeightKg() + " kg");
//            System.out.println("Blood Type: " + person.getBody().getBloodType());
//            System.out.println("=================================");
//        }
//    }
//}