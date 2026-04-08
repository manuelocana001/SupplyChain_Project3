import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

np.random.seed(42)
random.seed(42)

CARRIERS = ['FedEx', 'UPS', 'DHL', 'USPS']

CARRIER_BASE_RATES = {
    'FedEx': 0.0055,
    'UPS':   0.0052,
    'DHL':   0.0048,
    'USPS':  0.0035
}

CARRIER_SERVICES = {
    'FedEx': ['Ground', 'Express', 'Overnight', '2-Day'],
    'UPS':   ['Ground', 'Express', 'Overnight', '2-Day', 'SurePost'],
    'DHL':   ['Express', 'International', 'eCommerce', 'Overnight'],
    'USPS':  ['Priority Mail', 'First Class', 'Ground Advantage', 'Express Mail']
}

REGIONS = ['Northeast', 'Southeast', 'Midwest', 'West', 'Southwest']

PRODUCT_CATEGORIES = [
    'Electronics', 'Apparel', 'Auto Parts', 'Medical Supplies',
    'Industrial Equipment', 'Consumer Goods', 'Food & Beverage', 'Books & Media'
]

ON_TIME_RATES = {
    'FedEx': 0.92,
    'UPS':   0.89,
    'DHL':   0.86,
    'USPS':  0.78
}

DAMAGE_RATES = {
    'FedEx': 0.008,
    'UPS':   0.010,
    'DHL':   0.012,
    'USPS':  0.018
}

# Typical miles between region pairs
REGION_DISTANCES = {
    ('Northeast',  'Northeast'):  150,
    ('Northeast',  'Southeast'):  900,
    ('Northeast',  'Midwest'):    800,
    ('Northeast',  'West'):      2800,
    ('Northeast',  'Southwest'): 2000,
    ('Southeast',  'Southeast'):  200,
    ('Southeast',  'Midwest'):    800,
    ('Southeast',  'West'):      2200,
    ('Southeast',  'Southwest'): 1200,
    ('Midwest',    'Midwest'):    300,
    ('Midwest',    'West'):      1800,
    ('Midwest',    'Southwest'): 1000,
    ('West',       'West'):       400,
    ('West',       'Southwest'):  800,
    ('Southwest',  'Southwest'):  350,
}

def get_distance(origin, destination):
    key = tuple(sorted([origin, destination]))
    base = REGION_DISTANCES.get(key, 500)
    return max(50, int(base * np.random.uniform(0.70, 1.30)))

# Test it
print("✅ Distance function loaded!")
print("Northeast → West:", get_distance('Northeast', 'West'), "miles")
print("Midwest → Midwest:", get_distance('Midwest', 'Midwest'), "miles")

def get_promised_days(service_type, distance):
    base = {
        'Overnight':       1,
        'Express Mail':    1,
        '2-Day':           2,
        'Express':         2 if distance < 1000 else 3,
        'International':   5,
        'Priority Mail':   2 if distance < 500 else 3,
        'Ground':          3 if distance < 500 else (5 if distance < 1500 else 7),
        'SurePost':        4 if distance < 500 else 7,
        'Ground Advantage':3 if distance < 500 else 6,
        'eCommerce':       3,
        'First Class':     3,
    }.get(service_type, 3)
    return base

# Test it
print("✅ Promised days function loaded!")
print("Overnight:", get_promised_days('Overnight', 500), "days")
print("Ground, short distance:", get_promised_days('Ground', 300), "days")
print("Ground, long distance:", get_promised_days('Ground', 2000), "days")

def get_actual_days(promised, carrier, ship_date, is_long_distance):
    month = ship_date.month
    is_q4 = month in [10, 11, 12]

    on_time_prob = ON_TIME_RATES[carrier]

    if is_q4:
        on_time_prob -= 0.10       # holiday season delays
    if is_long_distance:
        on_time_prob -= 0.05       # longer routes = more risk

    on_time_prob = max(0.50, on_time_prob)

    if random.random() < on_time_prob:
        return promised + random.choice([0, 0, 0, -1])  # on time or 1 day early
    else:
        delay = random.choices([1, 2, 3, 4], weights=[0.50, 0.30, 0.15, 0.05])[0]
        if is_q4:
            delay += random.choice([0, 1])   # Q4 delays are worse
        return promised + delay

# Test it
test_date_normal = datetime(2023, 6, 15)   # June - normal season
test_date_q4     = datetime(2023, 11, 20)  # November - holiday season

print("✅ Actual days function loaded!")
print("FedEx, June, short:   ", get_actual_days(3, 'FedEx', test_date_normal, False), "days")
print("USPS, November, long: ", get_actual_days(7, 'USPS',  test_date_q4,     True),  "days")

def calculate_costs(carrier, service, weight, distance, ship_date):
    base_rate  = CARRIER_BASE_RATES[carrier]
    multiplier = {
        'Ground': 1.0, 'Express': 1.8, 'Overnight': 3.2, '2-Day': 2.1,
        'SurePost': 0.85, 'International': 2.5, 'eCommerce': 0.90,
        'Priority Mail': 1.2, 'First Class': 0.75,
        'Ground Advantage': 0.80, 'Express Mail': 2.8
    }.get(service, 1.0)

    weight_factor = weight ** 0.85
    quoted = round(max(3.50, base_rate * multiplier * weight_factor * (distance ** 0.6)), 2)

    # Actual cost includes surcharges
    surcharge_prob = 0.35
    if ship_date.month in [10, 11, 12]:
        surcharge_prob = 0.55      # Q4 peak surcharges
    if carrier in ['FedEx', 'UPS']:
        surcharge_prob += 0.05     # premium carriers add more fees

    if random.random() < surcharge_prob:
        actual = round(quoted * (1 + np.random.uniform(0.05, 0.25)), 2)
    else:
        actual = quoted

    return quoted, actual

# Test it
test_date = datetime(2023, 6, 15)
q, a = calculate_costs('FedEx', 'Ground', 10, 500, test_date)
print("✅ Cost function loaded!")
print(f"FedEx Ground, 10lbs, 500 miles → quoted: ${q}, actual: ${a}")

q, a = calculate_costs('USPS', 'Priority Mail', 2, 300, test_date)
print(f"USPS Priority, 2lbs, 300 miles  → quoted: ${q}, actual: ${a}")

def generate_shipments(n=10000):
    print(f"\nGenerating {n:,} shipment records...")
    records = []

    start_date       = datetime(2023, 1, 1)
    carrier_weights  = [0.30, 0.28, 0.22, 0.20]
    region_weights   = [0.28, 0.22, 0.25, 0.18, 0.07]
    category_weights = [0.18, 0.22, 0.12, 0.08, 0.10, 0.20, 0.06, 0.04]

    for i in range(n):
        # Date — slightly more volume in Q4
        day_offset = int(np.random.choice(
            range(365),
            p=np.array([1.0]*273 + [1.3]*92) / (273*1.0 + 92*1.3)
        ))
        ship_date = start_date + timedelta(days=day_offset)

        # Carrier & service
        carrier  = np.random.choice(CARRIERS, p=carrier_weights)
        services = CARRIER_SERVICES[carrier]
        service  = random.choice(services)

        # Geography
        origin      = np.random.choice(REGIONS, p=region_weights)
        destination = np.random.choice(REGIONS, p=region_weights)
        distance    = get_distance(origin, destination)
        is_long     = distance > 1500

        # Weight
        weight = round(np.random.choice(
            [np.random.uniform(0.1, 5),
             np.random.uniform(5, 30),
             np.random.uniform(30, 150)],
            p=[0.50, 0.35, 0.15]
        ), 2)

        category = np.random.choice(PRODUCT_CATEGORIES, p=category_weights)

        # Costs
        quoted_cost, actual_cost = calculate_costs(
            carrier, service, weight, distance, ship_date
        )

        # Delivery
        promised_days = get_promised_days(service, distance)
        actual_days   = get_actual_days(promised_days, carrier, ship_date, is_long)
        on_time       = actual_days <= promised_days

        # Damage
        base_damage = DAMAGE_RATES[carrier]
        if weight > 50:   base_damage *= 1.5
        if is_long:       base_damage *= 1.3
        damage_reported = random.random() < base_damage

        records.append({
            'shipment_id':            f'SHP-{2023000 + i + 1}',
            'ship_date':              ship_date.strftime('%Y-%m-%d'),
            'ship_month':             ship_date.month,
            'ship_quarter':           f'Q{(ship_date.month-1)//3 + 1}',
            'carrier':                carrier,
            'service_type':           service,
            'origin_region':          origin,
            'destination_region':     destination,
            'distance_miles':         distance,
            'weight_lbs':             weight,
            'shipment_category':      category,
            'quoted_cost':            quoted_cost,
            'actual_cost':            actual_cost,
            'cost_variance':          round(actual_cost - quoted_cost, 2),
            'promised_delivery_days': promised_days,
            'actual_delivery_days':   actual_days,
            'days_late':              max(0, actual_days - promised_days),
            'on_time':                on_time,
            'damage_reported':        damage_reported,
        })

        if (i + 1) % 2000 == 0:
            print(f"  ✓ {i+1:,} records generated...")

    return pd.DataFrame(records)

# Test it
df = generate_shipments(10000)
print(f"\n✅ Dataset created! Shape: {df.shape}")
print(df.head(3))

def save_dataset(df):
    output_dir  = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw')
    output_path = os.path.join(output_dir, 'logistics_shipments.csv')
    os.makedirs(output_dir, exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"\n✅ File saved!")
    print(f"   Location: {output_path}")
    print(f"   Size: {os.path.getsize(output_path)/1024:.1f} KB")
    print(f"   Rows: {len(df):,}")
    print(f"   Columns: {len(df.columns)}")

save_dataset(df)