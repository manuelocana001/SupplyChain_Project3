import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import matplotlib
matplotlib.use('Agg')

# Load the dataset
df = pd.read_csv('../data/raw/logistics_shipments.csv')

print("✅ Data loaded successfully!")
print(f"   Rows: {len(df):,}")
print(f"   Columns: {len(df.columns)}")
print(f"\nColumn names:")
print(df.columns.tolist())

# Basic summary statistics
print("\n── Dataset Summary ──────────────────────────────────────")
print(f"Date range:        {df['ship_date'].min()} → {df['ship_date'].max()}")
print(f"Total spend:       ${df['actual_cost'].sum():,.2f}")
print(f"Avg cost:          ${df['actual_cost'].mean():,.2f}")
print(f"Total overcharges: ${df['cost_variance'].sum():,.2f}")
print(f"On-time rate:      {df['on_time'].mean()*100:.1f}%")
print(f"Damage rate:       {df['damage_reported'].mean()*100:.2f}%")
print(f"\nShipments per carrier:")
print(df['carrier'].value_counts().to_string())

# Chart 1: Average cost by carrier
carrier_cost = df.groupby('carrier')['actual_cost'].mean().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
bars = plt.bar(carrier_cost.index, carrier_cost.values, 
               color=['#E74C3C', '#3498DB', '#2ECC71', '#F39C12'])
plt.title('Average Shipping Cost by Carrier (2023)', fontsize=14, fontweight='bold')
plt.xlabel('Carrier')
plt.ylabel('Average Cost ($)')
for bar, val in zip(bars, carrier_cost.values):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
             f'${val:.2f}', ha='center', fontsize=11)
plt.tight_layout()
plt.savefig('../data/processed/chart1_carrier_cost.png')
print("✅ Chart 1 saved!")

# Chart 2: On-time performance by carrier
carrier_ontime = df.groupby('carrier')['on_time'].mean() * 100
carrier_ontime = carrier_ontime.sort_values(ascending=False)

plt.figure(figsize=(8, 5))
bars = plt.bar(carrier_ontime.index, carrier_ontime.values,
               color=['#E74C3C', '#3498DB', '#2ECC71', '#F39C12'])
plt.title('On-Time Delivery Rate by Carrier (2023)', fontsize=14, fontweight='bold')
plt.xlabel('Carrier')
plt.ylabel('On-Time Rate (%)')
plt.ylim(0, 100)
for bar, val in zip(bars, carrier_ontime.values):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
             f'{val:.1f}%', ha='center', fontsize=11)
plt.tight_layout()
plt.savefig('../data/processed/chart2_ontime_performance.png')
print("✅ Chart 2 saved!")

# Chart 3: Monthly volume and on-time trend
monthly = df.groupby('ship_month').agg(
    total_shipments=('shipment_id', 'count'),
    on_time_pct=('on_time', lambda x: x.mean() * 100)
).reset_index()

fig, ax1 = plt.subplots(figsize=(10, 5))

# Bar chart for volume
ax1.bar(monthly['ship_month'], monthly['total_shipments'],
        color='#3498DB', alpha=0.7, label='Shipments')
ax1.set_xlabel('Month')
ax1.set_ylabel('Total Shipments', color='#3498DB')
ax1.set_xticks(range(1, 13))
ax1.set_xticklabels(['Jan','Feb','Mar','Apr','May','Jun',
                      'Jul','Aug','Sep','Oct','Nov','Dec'])

# Line chart for on-time rate
ax2 = ax1.twinx()
ax2.plot(monthly['ship_month'], monthly['on_time_pct'],
         color='#E74C3C', marker='o', linewidth=2, label='On-Time %')
ax2.set_ylabel('On-Time Rate (%)', color='#E74C3C')
ax2.set_ylim(60, 100)

plt.title('Monthly Shipment Volume & On-Time Rate (2023)', fontsize=14, fontweight='bold')
fig.tight_layout()
plt.savefig('../data/processed/chart3_monthly_trends.png')
print("✅ Chart 3 saved!")

# Chart 4: Total overcharges by carrier
carrier_overcharge = df.groupby('carrier')['cost_variance'].sum().sort_values(ascending=False)

plt.figure(figsize=(8, 5))
bars = plt.bar(carrier_overcharge.index, carrier_overcharge.values,
               color=['#E74C3C', '#3498DB', '#2ECC71', '#F39C12'])
plt.title('Total Overcharges by Carrier (2023)', fontsize=14, fontweight='bold')
plt.xlabel('Carrier')
plt.ylabel('Total Overcharge ($)')
for bar, val in zip(bars, carrier_overcharge.values):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5,
             f'${val:,.2f}', ha='center', fontsize=11)
plt.tight_layout()
plt.savefig('../data/processed/chart4_overcharges.png')
print("✅ Chart 4 saved!")

# Chart 5: On-time rate by carrier and quarter
pivot = df.groupby(['ship_quarter', 'carrier'])['on_time'].mean() * 100
pivot = pivot.unstack()

pivot.plot(kind='bar', figsize=(10, 6), colormap='Set2')
plt.title('On-Time Rate by Carrier and Quarter (2023)', fontsize=14, fontweight='bold')
plt.xlabel('Quarter')
plt.ylabel('On-Time Rate (%)')
plt.ylim(0, 100)
plt.legend(title='Carrier')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('../data/processed/chart5_carrier_quarter_ontime.png')
print("✅ Chart 5 saved!")



