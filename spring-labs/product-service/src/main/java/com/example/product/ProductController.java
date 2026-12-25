package com.example.product;

import java.util.List;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicLong;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;

@RestController
@RequestMapping("/api/products")
public class ProductController {
    public record Product(Long id, String name, double price) {}
    private final ConcurrentHashMap<Long, Product> entries = new ConcurrentHashMap<>();
    private final AtomicLong sequence = new AtomicLong();

    @GetMapping
    public List<Product> list() { return List.copyOf(entries.values()); }

    @GetMapping("/{id}")
    public Product get(@PathVariable Long id) {
        Product entry = entries.get(id);
        if (entry == null) throw new ResponseStatusException(HttpStatus.NOT_FOUND);
        return entry;
    }

    @PostMapping
    public Product create(@RequestBody Product input) {
        long id = sequence.incrementAndGet();
        Product entry = new Product(id, input.name(), input.price());
        entries.put(id, entry);
        return entry;
    }
}
