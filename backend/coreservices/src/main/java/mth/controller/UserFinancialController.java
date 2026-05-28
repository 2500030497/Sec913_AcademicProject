package mth.controller;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import mth.models.UserFinancialProfile;
import mth.services.UserFinancialService;

@RestController
@RequestMapping("/financial")
@CrossOrigin("*")
public class UserFinancialController {

    @Autowired
    private UserFinancialService service;

    @PostMapping("/save")
    public UserFinancialProfile save(
            @RequestBody UserFinancialProfile profile
    ) {

        return service.saveProfile(profile);
    }

    @GetMapping("/{userId}")
    public UserFinancialProfile get(
            @PathVariable Long userId
    ) {

        return service.getProfile(userId);
    }
}