import json
import os

notebook_path = "Week 6/recommendations.ipynb"
with open(notebook_path, 'r', encoding='utf-8') as f:
    nb = json.load(f)

rec_md = r'''# 🏆 Final Strategic Recommendations

Based on the Smart Suggestion System's output, we recommend the following products to maximize revenue and user satisfaction:

### 🎯 1. High-Value Hardware Recommendations (Upsells)
*   **Processor Upgrade**: i7/Ryzen 7 Tiers (Targeting 15 surveyed users) - Potential Revenue: **₹36,000**
*   **Storage Upgrade**: 512GB/1TB NVMe SSDs (Targeting 10 surveyed users) - Potential Revenue: **₹10,000**
*   **Graphics Performance**: High-End SKU Recommendations (Focusing on Gaming/Creatives) - Potential Revenue: **₹20,000**

### 🎒 2. High-Volume Accessory Recommendations (Cross-Sells)
*   **Must-Have Software**: Microsoft Office Home & Student 2024 (Highest single item value)
*   **Essential Peripheral**: HP Wireless Optical Mouse (Found in nearly all transaction rules)
*   **Portability**: High-Quality Laptop Bags (Top choice for the 18-22 age demographic)
*   **Connectivity**: 7-in-1 USB-C Hubs (Solving the 'Limited Ports' issue found in survey)

### 🚀 3. Recommended "Profit-First" Bundle
**The 'Work-Ready' Bundle**: RAM Upgrade + Microsoft Office + Wireless Mouse
*   **Logic**: Leverages the "Bundle Effect" to push conversion to **25%**.
*   **Business Impact**: Turns a potential loss into a **+22% ROI** campaign.
'''

nb['cells'].append({
    "cell_type": "markdown",
    "id": "final-recommendations",
    "metadata": {},
    "source": [line + "\n" for line in rec_md.split("\n")]
})

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)

print("Successfully added Final Strategic Recommendations cell.")
