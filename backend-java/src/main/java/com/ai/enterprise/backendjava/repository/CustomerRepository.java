package com.ai.enterprise.backendjava.repository;

import com.ai.enterprise.backendjava.model.Customer;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface CustomerRepository extends JpaRepository<Customer, Long> {
}
