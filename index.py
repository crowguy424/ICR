import random
import statistics

# ==============================
# CORE ICR FUNCTIONS
# ==============================

def icr(income, costs):
    if costs <= 0:
        raise ValueError("Costs must be greater than zero")
    return income / costs


def icr_status(value):
    if value < 1:
        return "Debt Zone"
    elif value < 1.5:
        return "Survival"
    elif value < 2:
        return "Tight"
    elif value < 3:
        return "Comfortable"
    elif value < 4:
        return "Strong"
    else:
        return "Elite"


# ==============================
# FINANCIAL PROFILE
# ==============================

class FinancialProfile:
    def __init__(self, monthly_income, monthly_costs, hours_worked=160):
        self.income = monthly_income
        self.costs = monthly_costs
        self.hours = hours_worked

    def base_icr(self):
        return icr(self.income, self.costs)

    def hourly_income(self):
        return self.income / self.hours

    def hours_to_fund_month(self):
        return self.costs / self.hourly_income()


# ==============================
# VARIABLE INCOME MODEL
# ==============================

class VariableIncomeModel:
    def __init__(self, income_list, monthly_costs):
        self.incomes = income_list
        self.costs = monthly_costs

    def average_icr(self):
        return sum(self.incomes) / len(self.incomes) / self.costs

    def worst_icr(self):
        return min(self.incomes) / self.costs

    def best_icr(self):
        return max(self.incomes) / self.costs

    def volatility(self):
        return statistics.stdev(self.incomes)


# ==============================
# INFLATION MODEL
# ==============================

def inflation_adjusted_icr(income, costs, inflation_rate):
    real_income = income / (1 + inflation_rate)
    real_costs = costs * (1 + inflation_rate)
    return icr(real_income, real_costs)


# ==============================
# SHOCK SIMULATION (MONTE CARLO)
# ==============================

class ShockSimulator:
    def __init__(self, income, costs, trials=10000):
        self.income = income
        self.costs = costs
        self.trials = trials

    def run(self):
        results = []
        for _ in range(self.trials):
            shock = random.uniform(0.4, 1.1)  # −60% to +10%
            shocked_income = self.income * shock
            results.append(icr(shocked_income, self.costs))

        return {
            "min_icr": min(results),
            "avg_icr": sum(results) / len(results),
            "survival_rate": sum(1 for r in results if r >= 1) / self.trials
        }


# ==============================
# OPTIMIZATION ENGINE
# ==============================

class ICR_Optimizer:
    def __init__(self, income, costs):
        self.income = income
        self.costs = costs

    def reduce_costs(self, percent):
        new_costs = self.costs * (1 - percent)
        return icr(self.income, new_costs)

    def increase_income(self, percent):
        new_income = self.income * (1 + percent)
        return icr(new_income, self.costs)

    def best_strategy(self, cost_cut, income_raise):
        icr_cost = self.reduce_costs(cost_cut)
        icr_income = self.increase_income(income_raise)

        if icr_cost > icr_income:
            return "Reduce Costs", icr_cost
        else:
            return "Increase Income", icr_income


# ==============================
# BREAKING POINT ANALYSIS
# ==============================

def income_breaking_point(income, costs):
    """
    Returns max % income drop survivable
    """
    return 1 - (costs / income)


# ==============================
# MAIN RUNNER
# ==============================

def main():
    print("\n=== ICR FINANCIAL SIMULATOR ===\n")

    # User profile (example: YOUR real numbers)
    profile = FinancialProfile(
        monthly_income=3927.23,
        monthly_costs=1115,
        hours_worked=160
    )

    base_icr = profile.base_icr()
    print(f"Base ICR: {base_icr:.2f}")
    print(f"Status: {icr_status(base_icr)}")

    print(f"Hours needed to fund one month of life: {profile.hours_to_fund_month():.1f}")

    # Variable income scenario
    variable_model = VariableIncomeModel(
        income_list=[2800, 4200, 3500, 5000],
        monthly_costs=1115
    )

    print("\n--- Variable Income Analysis ---")
    print(f"Average ICR: {variable_model.average_icr():.2f}")
    print(f"Worst ICR: {variable_model.worst_icr():.2f}")
    print(f"Best ICR: {variable_model.best_icr():.2f}")
    print(f"Income Volatility (std dev): {variable_model.volatility():.2f}")

    # Inflation
    infl_icr = inflation_adjusted_icr(profile.income, profile.costs, 0.032)
    print(f"\nInflation-adjusted ICR (3.2%): {infl_icr:.2f}")

    # Shock simulation
    simulator = ShockSimulator(profile.income, profile.costs)
    shock_results = simulator.run()

    print("\n--- Shock Simulation ---")
    print(f"Minimum ICR observed: {shock_results['min_icr']:.2f}")
    print(f"Average ICR observed: {shock_results['avg_icr']:.2f}")
    print(f"Survival probability: {shock_results['survival_rate']*100:.1f}%")

    # Optimization
    optimizer = ICR_Optimizer(profile.income, profile.costs)
    strategy, best_icr = optimizer.best_strategy(cost_cut=0.15, income_raise=0.15)

    print("\n--- Optimization ---")
    print(f"Best Strategy: {strategy}")
    print(f"Resulting ICR: {best_icr:.2f}")

    # Breaking point
    break_point = income_breaking_point(profile.income, profile.costs)
    print(f"\nMax income drop survivable: {break_point*100:.1f}%")

    print("\n=== END OF SIMULATION ===\n")


if __name__ == "__main__":
    main()
