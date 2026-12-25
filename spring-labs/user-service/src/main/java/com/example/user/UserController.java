package com.example.user;

import java.util.List;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicLong;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;

@RestController
@RequestMapping("/api/users")
public class UserController {
    public record User(Long id, String name, String email) {}
    private final ConcurrentHashMap<Long, User> entries = new ConcurrentHashMap<>();
    private final AtomicLong sequence = new AtomicLong();

    @GetMapping
    public List<User> list() { return List.copyOf(entries.values()); }

    @GetMapping("/{id}")
    public User get(@PathVariable Long id) {
        User entry = entries.get(id);
        if (entry == null) throw new ResponseStatusException(HttpStatus.NOT_FOUND);
        return entry;
    }

    @PostMapping
    public User create(@RequestBody User input) {
        long id = sequence.incrementAndGet();
        User entry = new User(id, input.name(), input.email());
        entries.put(id, entry);
        return entry;
    }
}
