package com.example.user;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class GreetingController {
    @Value("${GREETING:Bonjour}") private String greeting;

    @GetMapping("/hello")
    public String hello() { return "Hello depuis Spring Boot!"; }

    @GetMapping("/greet")
    public String greet() { return greeting + " depuis Spring Boot!"; }
}
