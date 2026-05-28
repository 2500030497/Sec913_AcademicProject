package mth.models;

import jakarta.persistence.*;

@Entity
@Table(name = "user_financial_profile")
public class UserFinancialProfile {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private Long userId;

    private Double monthlyIncome;

    private Double savingsGoal;

    private Double housingBudget;

    private Double foodBudget;

    private Double travelBudget;

    private Double utilitiesBudget;

    private Double entertainmentBudget;

    private Double savingsInvestment;

    // ===== GETTERS AND SETTERS =====

    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public Long getUserId() {
        return userId;
    }

    public void setUserId(Long userId) {
        this.userId = userId;
    }

    public Double getMonthlyIncome() {
        return monthlyIncome;
    }

    public void setMonthlyIncome(Double monthlyIncome) {
        this.monthlyIncome = monthlyIncome;
    }

    public Double getSavingsGoal() {
        return savingsGoal;
    }

    public void setSavingsGoal(Double savingsGoal) {
        this.savingsGoal = savingsGoal;
    }

    public Double getHousingBudget() {
        return housingBudget;
    }

    public void setHousingBudget(Double housingBudget) {
        this.housingBudget = housingBudget;
    }

    public Double getFoodBudget() {
        return foodBudget;
    }

    public void setFoodBudget(Double foodBudget) {
        this.foodBudget = foodBudget;
    }

    public Double getTravelBudget() {
        return travelBudget;
    }

    public void setTravelBudget(Double travelBudget) {
        this.travelBudget = travelBudget;
    }

    public Double getUtilitiesBudget() {
        return utilitiesBudget;
    }

    public void setUtilitiesBudget(Double utilitiesBudget) {
        this.utilitiesBudget = utilitiesBudget;
    }

    public Double getEntertainmentBudget() {
        return entertainmentBudget;
    }

    public void setEntertainmentBudget(Double entertainmentBudget) {
        this.entertainmentBudget = entertainmentBudget;
    }

    public Double getSavingsInvestment() {
        return savingsInvestment;
    }

    public void setSavingsInvestment(Double savingsInvestment) {
        this.savingsInvestment = savingsInvestment;
    }
}