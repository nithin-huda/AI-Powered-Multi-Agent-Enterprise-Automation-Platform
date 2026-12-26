package com.ai.enterprise.backendjava.controller;

import com.ai.enterprise.backendjava.model.Invoice;
import com.ai.enterprise.backendjava.repository.InvoiceRepository;
import com.ai.enterprise.backendjava.repository.SubscriptionRepository;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/v1/invoices")
public class InvoiceController {

    private final InvoiceRepository invoiceRepository;
    private final SubscriptionRepository subscriptionRepository;

    public InvoiceController(InvoiceRepository invoiceRepository, SubscriptionRepository subscriptionRepository) {
        this.invoiceRepository = invoiceRepository;
        this.subscriptionRepository = subscriptionRepository;
    }

    @PostMapping
    public Invoice generateInvoice(@RequestParam Long subscriptionId, @RequestParam Double amount) {
        return subscriptionRepository.findById(subscriptionId)
                .map(subscription -> {
                    Invoice invoice = new Invoice(subscription, amount);
                    return invoiceRepository.save(invoice);
                })
                .orElseThrow(() -> new RuntimeException("Subscription not found"));
    }

    @GetMapping
    public List<Invoice> getAllInvoices() {
        return invoiceRepository.findAll();
    }
}
