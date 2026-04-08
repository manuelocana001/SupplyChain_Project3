# 🚚 Project 3: End-to-End Logistics Cost & Shipping Performance Analytics

## Overview
Analysis of 10,000 shipments across 4 carriers (FedEx, UPS, DHL, USPS) to identify 
cost savings opportunities and optimize carrier-lane allocation for 2023.

## 🛠️ Tools & Technologies
- **Python** — Data generation & analysis (pandas, matplotlib)
- **SQL/SQLite** — 12 analytical queries with business insights
- **Tableau Public** — 2 interactive dashboards
- **GitHub** — Version control & portfolio

## 📊 Dashboards
- [Operations Dashboard](https://public.tableau.com/app/profile/manuel.ramirez3002/viz/SupplyChain_Project3_Logistics)
- [Finance Dashboard](https://public.tableau.com/app/profile/manuel.ramirez3002/viz/SupplyChain_Project3_Logistics)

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