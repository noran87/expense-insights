import pandas as pd

df = pd.read_csv("data/expenses_ summary.csv")

total_expenses_amount = df["Amount"].sum()

print(f'\nTotal Expenses Amount = {total_expenses_amount}\n')

spending_by_category = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)

print("Spending by Category:")
for category, amount in spending_by_category.items():
    print(f"{category}: {amount}")
    
highest_expense = df.loc[df["Amount"].idxmax()]

print(f"\nHighest expense:\n{highest_expense['Category']} = {highest_expense['Amount']}")