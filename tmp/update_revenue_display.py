import json

notebook_path = "Week 6/recommendations.ipynb"
with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

# The new code for the Business Analysis cell
# This version explicitly prints the totals to show "Generated Revenue" 
new_code = r'''# ------------------ BUSINESS ANALYSIS: REVENUE ESTIMATION ------------------

# In this final refined analysis, we calculate the EXACT total revenue 
# from both high-ticket Hardware and Association-Rule based Accessories.

business_analysis_data = []
conversion_rate = 0.2 
survey_users = 53

# 1. Hardware Configuration Upgrades (Survey Hits)
hardware_upgrades = [
    {"Item": "Processor Upgrade (i5 to i7 Tier)", "Hits": 15, "Price": 12000},
    {"Item": "Storage (SSD) Upgrade (NVMe 512GB/1TB)", "Hits": 10, "Price": 5000},
    {"Item": "RAM Upgrade (to 16GB/32GB)", "Hits": 11, "Price": 4000},
    {"Item": "Battery Accessory/Replacement", "Hits": 13, "Price": 3000},
    {"Item": "Graphics/High-End GPU Upgrade", "Hits": 4, "Price": 25000}
]

for hw in hardware_upgrades:
    est_buyers = hw["Hits"] * conversion_rate
    revenue = est_buyers * hw["Price"]
    business_analysis_data.append({
        "Item": hw["Item"],
        "Type": "Upsell",
        "Estimated_Buyers": round(est_buyers, 2),
        "Price": hw["Price"],
        "Revenue": int(revenue)
    })

# 2. Accessory Cross-sell Items (Association Rules)
for _, rule in rules.iterrows():
    support = rule['support']
    consequents = list(rule['consequents'])
    for item in consequents:
        price = get_price(item)
        if price > 0:
            est_buyers = support * survey_users * conversion_rate
            revenue = est_buyers * price
            business_analysis_data.append({
                "Item": item,
                "Type": "Cross-sell",
                "Estimated_Buyers": round(est_buyers, 2),
                "Price": price,
                "Revenue": int(revenue)
            })

# Create Final Table
df_business = pd.DataFrame(business_analysis_data)
df_business = df_business.sort_values("Revenue", ascending=False).drop_duplicates("Item")
df_business.reset_index(drop=True, inplace=True)

# CALCULATE TOTALS
total_revenue = df_business["Revenue"].sum()
marketing_cost = 100000
net_profit_loss = total_revenue - marketing_cost

display(Markdown("### 📊 FINAL REVENUE GENERATION TABLE"))
display(df_business[["Item", "Type", "Estimated_Buyers", "Price", "Revenue"]])

# EXPLICIT SUMMARY (To show generated revenue in the code output)
print("-" * 50)
print(f"💰 TOTAL REVENUE GENERATED:  ₹{total_revenue:,}")
print(f"💸 TOTAL MARKETING COST:    ₹{marketing_cost:,}")
print(f"📈 NET PROFIT / LOSS:        ₹{net_profit_loss:,}")
print("-" * 50)

if net_profit_loss > 0:
    print("✅ SUCCESS: The combined strategy generates a net profit!")
else:
    print("⚠️ WARNING: The current strategy is near break-even. Use 'Bundles' to reach profit.")'''

# Find the cell and update it
for cell in nb['cells']:
    if cell['cell_type'] == 'code' and 'BUSINESS ANALYSIS: REVENUE ESTIMATION' in "".join(cell['source']):
        cell['source'] = [line + "\n" for line in new_code.split("\n")]
        cell['source'][-1] = cell['source'][-1].rstrip()
        break

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)

print("Successfully updated notebook to show explicit generated revenue and profit totals.")
