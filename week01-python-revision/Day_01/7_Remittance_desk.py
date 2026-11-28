# A customer gives an amount in BDT. Print what they get in USD, EUR and SAR, using rates stored as variables at the top, rounded to 2 decimals.

# Enter BDT: 5000
# USD: 40.98 | EUR: 37.31 | SAR: 153.85

bdt_amount = float(input("Enter BDT: "))
usd_rate = 122
eur_rate = 134
sar_rate = 32.5
print(f"USD: {round(bdt_amount / usd_rate, 2)} | EUR: {round(bdt_amount / eur_rate, 2)} | SAR: {round(bdt_amount / sar_rate, 2)}")
