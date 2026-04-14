# 🚚 Project 3: End-to-End Logistics Cost & Shipping Performance Analytics

## Overview
Analysis of 10,000 shipments across 4 carriers (FedEx, UPS, DHL, USPS) to identify 
cost savings opportunities and optimize carrier-lane allocation for 2023.

## 🛠️ Tools & Technologies
- **Python** — Data generation & analysis (pandas, matplotlib)
- **SQL/SQLite** — 12 analytical queries with business insights
- **Tableau Public** — 2 interactive dashboards
- **GitHub** — Version control & portfolio

## 📊 Deliverables

### Dual-Dashboard Solution

**[Finance Dashboard - Cost Analysis](https://public.tableau.com/app/profile/manuel.ramirez3002/viz/FinanceDashboard-LogisticsCost/Dashboard1)**

Designed for finance team leadership to track spending and identify cost-saving opportunities:
- **KPI Cards:** 10,000 shipments, $83,869 total cost, $5,246 in overcharges (6.3% of spend)
- **Cost by Carrier:** FedEx highest spend, USPS most cost-effective
- **Overcharges by Quarter:** Q4 spike to $2,048 (nearly double other quarters) - negotiate surcharge caps
- **Cost Trend Analysis:** Monthly spend patterns across 4 carriers over 12 months

**[Operations Dashboard - Delivery Performance](https://public.tableau.com/app/profile/manuel.ramirez3002/viz/OperationsDashboard-DeliveryPerformance/Dashboard2)**

Designed for operations team to monitor service quality and carrier performance:
- **KPI Cards:** 83% average on-time delivery, 142 damaged shipments
- **OTD% by Carrier:** FedEx leads at 88%, USPS worst at 74% (avoid in Q4)
- **Carrier Scorecard:** Comprehensive ranking table with OTD%, cost, and damage metrics
- **Damage by Category:** Apparel and Electronics show highest damage rates (1.8%)

### Key Insights
- **$5,246 overcharge recovery opportunity** (6.3% of total spend)
- **Q4 surcharge management:** Overcharges double in Q4 - negotiate annual caps with carriers
- **Carrier optimization:** FedEx expensive but reliable (88% OTD), USPS cheap but unreliable (74% OTD)
- **Category-specific routing:** Route Medical Supplies and Apparel through lower-damage carriers

## 🔍 Key Findings
- **$83,868** total shipping spend in 2023
- **$5,246** lost to carrier overcharges (6.3% of total spend)
- **FedEx** most expensive carrier ($9.88 avg) but best on-time rate (88.3%)
- **USPS** cheapest ($5.61 avg) but worst on-time rate (74.2%)
- **Q4 overcharges spike to $2,048** — nearly double any other quarter
- **142 damaged shipments** identified across all carriers

## 📁 Project Structure

SupplyChain_Project3/
├── data/
│   ├── raw/                  → Generated dataset (10,000 shipments)
│   └── processed/            → Charts and visualizations
├── python/
│   ├── generate_data.py      → Dataset generation script
│   └── analyze_logistics.py  → EDA and chart generation
├── sql/
│   └── logistics_queries.sql → 12 SQL queries with insights
├── tableau/                  → Tableau workbook
└── README.md

## 💡 Business Recommendations
1. **Reduce FedEx volume** on long-distance lanes — switch to UPS for better value
2. **Avoid USPS in Q4** — on-time rate crashes to 67.3% during holiday season
3. **Negotiate Q4 surcharge caps** with all carriers — overcharges double in Q4
4. **Review Medical Supplies handling** — highest damage rate at 1.8%

## 🗂️ Portfolio Projects
- ✅ Project 1: Supplier Performance Dashboard
- ✅ Project 2: Inventory Optimization (ABC-XYZ Analysis)
- ✅ Project 3: Logistics Cost & Shipping Performance (this project)
