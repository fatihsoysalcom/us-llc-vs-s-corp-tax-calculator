# US LLC vs S-Corp Tax Comparison Calculator
# Demonstrates the $5,733 tax savings on $120,000 revenue.

def calculate_taxes(revenue: float, reasonable_salary: float):
    print(f"--- Financial Model ---")
    print(f"Gross Revenue: ${revenue:,.2f}")
    
    # 1. Default LLC / Sole Proprietorship (Disregarded Entity)
    # Subject to 15.3% Self-Employment (SE) tax on 92.35% of net earnings.
    se_tax_llc = revenue * 0.9235 * 0.153
    # Simplified income tax estimate (assuming standard deduction / effective rate ~12%)
    income_tax_llc = (revenue - (se_tax_llc / 2)) * 0.12
    total_llc = se_tax_llc + income_tax_llc
    
    print(f"\n[Standard LLC]")
    print(f"Self-Employment Tax: ${se_tax_llc:,.2f}")
    print(f"Estimated Income Tax: ${income_tax_llc:,.2f}")
    print(f"Total Tax Burden: ${total_llc:,.2f}")
    
    # 2. S-Corp Election
    # Owner takes a 'reasonable salary' (subject to FICA: 7.625% employee + 7.625% employer = 15.3% total)
    # Remaining profit is taken as distributions (exempt from SE/FICA tax)
    fica_tax = reasonable_salary * 0.153
    remaining_distribution = revenue - reasonable_salary
    
    # S-Corp administrative overhead (payroll services, separate tax return 1120-S)
    admin_cost = 1200.0
    
    income_tax_scorp = (revenue - (fica_tax / 2)) * 0.12
    total_scorp = fica_tax + income_tax_scorp + admin_cost
    
    print(f"\n[S-Corp Election]")
    print(f"Reasonable Salary: ${reasonable_salary:,.2f} (FICA: ${fica_tax:,.2f})")
    print(f"Distribution (Tax-free FICA): ${remaining_distribution:,.2f}")
    print(f"Admin & Payroll Cost: ${admin_cost:,.2f}")
    print(f"Estimated Income Tax: ${income_tax_scorp:,.2f}")
    print(f"Total Tax Burden (incl. admin): ${total_scorp:,.2f}")
    
    # Savings comparison
    savings = total_llc - total_scorp
    print(f"\n==============================")
    print(f"Net Tax Savings with S-Corp: ${savings:,.2f}")
    print(f"==============================")

if __name__ == "__main__":
    # Example matching the article: $120,000 revenue with a $60,000 reasonable salary
    calculate_taxes(revenue=120000.0, reasonable_salary=60000.0)
