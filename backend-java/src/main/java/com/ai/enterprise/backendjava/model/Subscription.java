package com.ai.enterprise.backendjava.model;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "subscriptions")
public class Subscription {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne
    @JoinColumn(name = "customer_id", nullable = false)
    private Customer customer;

    @Column(name = "plan_type", nullable = false)
    private String planType;

    @Column(nullable = false)
    private String status = "PENDING";

    @Column(name = "start_date")
    private LocalDateTime startDate = LocalDateTime.now();

    public Subscription() {}

    public Subscription(Customer customer, String planType) {
        this.customer = customer;
        this.planType = planType;
    }

    // Getters and Setters
    public Long getId() { return id; }
    public Customer getCustomer() { return customer; }
    public void setCustomer(Customer customer) { this.customer = customer; }
    public String getPlanType() { return planType; }
    public void setPlanType(String planType) { this.planType = planType; }
    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }
    public LocalDateTime getStartDate() { return startDate; }
}
