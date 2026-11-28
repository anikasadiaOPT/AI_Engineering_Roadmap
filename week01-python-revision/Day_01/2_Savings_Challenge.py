#you save 1 taka on day 1, 2 on day 2, and so on up to day 100. Print your total savings.

total_savings = 0
for day in range(1, 101):
    total_savings += day
print(f"Total savings after 100 days: {total_savings} taka")