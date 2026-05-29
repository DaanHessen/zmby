package dev.zmb2.config;

import net.datafaker.Faker;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
@Deprecated // keepin' it only cuz I might still want to use it later I guess
public class FakerConfig {

    @Bean
    public Faker faker() { return new Faker(); }
}
