package com.example.order;

import java.time.LocalDateTime;
import java.util.List;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicLong;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.client.RestClient;
import org.springframework.web.client.RestClientResponseException;
import org.springframework.web.client.ResourceAccessException;
import org.springframework.web.server.ResponseStatusException;

@RestController
@RequestMapping("/api/orders")
public class OrderController {
    public record OrderInput(Long userId, Long productId) {}
    public record Order(Long id, Long userId, Long productId, LocalDateTime createdAt) {}
    private final ConcurrentHashMap<Long, Order> orders = new ConcurrentHashMap<>();
    private final AtomicLong sequence = new AtomicLong();
    private final RestClient users;
    private final RestClient products;

    public OrderController(@Value("${USER_SERVICE_URL:http://localhost:8081}") String userUrl,
                           @Value("${PRODUCT_SERVICE_URL:http://localhost:8082}") String productUrl) {
        users = RestClient.create(userUrl);
        products = RestClient.create(productUrl);
    }

    @GetMapping
    public List<Order> list() { return List.copyOf(orders.values()); }

    @GetMapping("/{id}")
    public Order get(@PathVariable Long id) {
        Order order = orders.get(id);
        if (order == null) throw new ResponseStatusException(HttpStatus.NOT_FOUND);
        return order;
    }

    @PostMapping
    public Order create(@RequestBody OrderInput input) {
        if (input.userId() == null || input.productId() == null)
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST);
        try {
            users.get().uri("/api/users/{id}", input.userId()).retrieve().toBodilessEntity();
            products.get().uri("/api/products/{id}", input.productId()).retrieve().toBodilessEntity();
        } catch (RestClientResponseException e) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "User or product not found");
        } catch (ResourceAccessException e) {
            throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE, "Related service unavailable");
        }
        long id = sequence.incrementAndGet();
        Order order = new Order(id, input.userId(), input.productId(), LocalDateTime.now());
        orders.put(id, order);
        return order;
    }
}
