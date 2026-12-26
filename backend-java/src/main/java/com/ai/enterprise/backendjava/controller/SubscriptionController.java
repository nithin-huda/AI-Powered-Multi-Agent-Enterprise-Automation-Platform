package com.ai.enterprise.backendjava.controller;

import com.ai.enterprise.backendjava.model.Subscription;
import com.ai.enterprise.backendjava.repository.SubscriptionRepository;
import com.ai.enterprise.backendjava.repository.CustomerRepository;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/v1/subscriptions")
public class SubscriptionController {

    private final SubscriptionRepository subscriptionRepository;
    private final CustomerRepository customerRepository;

    public SubscriptionController(SubscriptionRepository subscriptionRepository, CustomerRepository customerRepository) {
        this.subscriptionRepository = subscriptionRepository;
        this.customerRepository = customerRepository;
    }

    @PostMapping
    public Subscription createSubscription(@RequestParam Long customerId, @RequestParam String planType) {
        return customerRepository.findById(customerId)
                .map(customer -> {
                    Subscription subscription = new Subscription(customer, planType);
                    return subscriptionRepository.save(subscription);
                })
                .orElseThrow(() -> new RuntimeException("Customer not found"));
    }

    @GetMapping
    public List<Subscription> getAllSubscriptions() {
        return subscriptionRepository.findAll();
    }
}
