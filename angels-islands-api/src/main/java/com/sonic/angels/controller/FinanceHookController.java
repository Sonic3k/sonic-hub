package com.sonic.angels.controller;

import com.sonic.angels.service.FinanceIngestService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

/**
 * SePay posts every transaction of a linked account here. SePay counts a delivery as done only on HTTP 200/201
 * with {"success": true}, so that is the answer even for a duplicate or a payload that could not be used
 * (those are kept in the webhook log instead of being retried for hours).
 */
@RestController
@RequestMapping("/api/finance/hooks")
public class FinanceHookController {

    private final FinanceIngestService ingest;

    public FinanceHookController(FinanceIngestService ingest) { this.ingest = ingest; }

    @PostMapping("/sepay")
    public ResponseEntity<Map<String, Object>> sepay(@RequestBody(required = false) String body) {
        ingest.receiveSepay(body);
        return ResponseEntity.ok(Map.of("success", true));
    }

    /** Open the URL in a browser to check it is reachable. */
    @GetMapping("/sepay")
    public Map<String, Object> ping() { return Map.of("ok", true); }
}
