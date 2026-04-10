import json
import os

notebook_path = "Week 6/recommendations.ipynb"
with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

# 1. CATEGORY BREAKDOWN LOGIC (Add after the business table)
breakdown_code = r'''# ------------------ REVENUE CATEGORY BREAKDOWN ------------------

# Grouping by Type to see the contribution of Cross-selling vs Upselling
df_breakdown = df_business.groupby("Type")["Revenue"].sum().reset_index()

print("\n💰 REVENUE CONTRIBUTION BY CATEGORY:")
for _, row in df_breakdown.iterrows():
    percentage = (row['Revenue'] / df_business['Revenue'].sum()) * 100
    print(f"🔹 {row['Type']}: ₹{row['Revenue']:,} ({percentage:.1f}%)")

# Key insight: Accessories (Cross-sells) provide high volume add-ons to Hardware!
'''

# 2. PATH TO PROFITABILITY SIMULATION
profit_sim_code = r'''# ------------------ PATH TO PROFITABILITY: OPTIMIZATION SCENARIOS ------------------

display(Markdown("## 🚀 Path to Profitability: Strategic Optimization"))

def calculate_scenario(population, conversion, marketing_cost=100000):
    # Scale current total revenue based on new population and conversion
    # Base: Revenue at 20% conversion for 53 users = ₹97,600 (approx)
    # Revenue = (Base_Revenue / 0.2 / 53) * conversion * population
    base_revenue = df_business["Revenue"].sum()
    scaled_revenue = (base_revenue / 0.20 / 53) * conversion * population
    roi = (scaled_revenue - marketing_cost) / marketing_cost
    return int(scaled_revenue), roi

# Define Scenarios
scenarios = {
    "A: Current (53 Users, 20% Conv)": calculate_scenario(53, 0.20),
    "B: 'Bundle Effect' (25% Conv)": calculate_scenario(53, 0.25),
    "C: 'Scale' (100 Users, 20% Conv)": calculate_scenario(100, 0.20),
    "D: 'Scale + Bundle' (100 Users, 25% Conv)": calculate_scenario(100, 0.25)
}

# Display Scenario Results
results_data = []
for name, (rev, roi) in scenarios.items():
    results_data.append({"Scenario": name, "Estimated Revenue": f"₹{rev:,}", "ROI": f"{roi*100:.1f}%", "Profitability": "🟢 Profit" if roi > 0 else "🔴 Loss"})

display(pd.DataFrame(results_data))

# Visualization: ROI Comparison
names = list(scenarios.keys())
rois = [s[1]*100 for s in scenarios.values()]

plt.figure(figsize=(10, 6))
colors = ['red' if r < 0 else 'green' for r in rois]
bars = plt.bar(names, rois, color=colors)
plt.axhline(0, color='black', linewidth=0.8)
plt.ylabel("ROI (%)")
plt.title("Path to Profit: ROI Across Optimization Scenarios")
plt.xticks(rotation=15)
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + (2 if yval > 0 else -10), f"{yval:.1f}%", ha='center', va='bottom', fontweight='bold')
plt.show()

display(Markdown("""
### 💡 Actionable Insights to Reach Profit:
1. **Implement 'Bundle Pricing'**: By pairing a RAM upgrade with a standard accessory (Cross-sell), we can realistically hit **25% conversion**, making the campaign profitable even with the small survey sample.
2. **Increase Lead Volume**: If the identical strategy is scaled to just **105 leads** (instead of 53), the marketing cost of ₹1L is easily covered, yielding high returns.
"""))
'''

# Find the ROI model cell and insert the new logic after it
# Or replace the existing targeted marketing section with these new detailed sections.

# I'll append these new cells to the end of the notebook.

nb['cells'] += [
    {
        "cell_type": "code",
        "execution_count": None,
        "id": "revenue-breakdown",
        "metadata": {},
        "outputs": [],
        "source": [line + "\n" for line in breakdown_code.split("\n")]
    },
    {
        "cell_type": "code",
        "execution_count": None,
        "id": "profit-simulation",
        "metadata": {},
        "outputs": [],
        "source": [line + "\n" for line in profit_sim_code.split("\n")]
    }
]

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)

print("Successfully added Profit Optimization and Cross-sell Breakdown sections.")
