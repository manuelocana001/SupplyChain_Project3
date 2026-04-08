-- ══════════════════════════════════════════════════════
-- Project 3: Logistics Cost & Shipping Performance
-- SQL Analysis Queries
-- ══════════════════════════════════════════════════════

-- ─────────────────────────────────────────────────────
-- Query 1: Shipment Volume by Carrier
--
-- KEY INSIGHTS:
-- • FedEx and UPS handle 58% of all shipments combined
-- • Heavy carrier concentration = limited negotiating power
-- • DHL and USPS are underutilized — opportunity to shift
--   volume and reduce costs
-- ─────────────────────────────────────────────────────
SELECT 
    carrier,
    COUNT(*) as total_shipments
FROM shipments
GROUP BY carrier
ORDER BY total_shipments DESC;

-- ─────────────────────────────────────────────────────
-- Query 2: Cost Analysis by Carrier
--
-- KEY INSIGHTS:
-- • FedEx is most expensive ($9.88 avg) AND overcharges most ($1,847 total)
-- • USPS is cheapest ($5.61 avg) with least overcharging ($592 total)
-- • ALL carriers overcharge vs quoted price — Finance team alert!
-- • Total overcharges across all carriers = $5,246 in one year
-- ─────────────────────────────────────────────────────
SELECT 
    carrier,
    COUNT(*) as total_shipments,
    ROUND(AVG(actual_cost), 2) as avg_cost,
    ROUND(AVG(cost_variance), 2) as avg_overcharge,
    ROUND(SUM(cost_variance), 2) as total_overcharge
FROM shipments
GROUP BY carrier
ORDER BY avg_cost DESC;

-- ─────────────────────────────────────────────────────
-- Query 3: On-Time Performance by Carrier
--
-- KEY INSIGHTS:
-- • FedEx leads on-time delivery at 88.3% — justifies premium price
-- • USPS worst at 74.2% — 1 in 4 shipments arrives late
-- • USPS also slowest when late (0.51 avg days late)
-- • Clear trade-off: pay more for FedEx or accept more delays with USPS
-- ─────────────────────────────────────────────────────
SELECT
    carrier,
    COUNT(*) as total_shipments,
    SUM(CASE WHEN on_time = 1 THEN 1 ELSE 0 END) as on_time_count,
    ROUND(AVG(CASE WHEN on_time = 1 THEN 100.0 ELSE 0 END), 1) as on_time_pct,
    ROUND(AVG(days_late), 2) as avg_days_late
FROM shipments
GROUP BY carrier
ORDER BY on_time_pct DESC;

-- ─────────────────────────────────────────────────────
-- Query 4: Quarterly Trends
--
-- KEY INSIGHTS:
-- • Q4 volume jumps to 3,117 shipments vs ~2,300 average — holiday surge!
-- • Q4 on-time rate drops to 76.1% — worst quarter by far
-- • Q4 overcharges spike to $2,048 — nearly double any other quarter
-- • Q2 is the best performing quarter (87.6% on-time, $1,096 overcharge)
-- ─────────────────────────────────────────────────────
SELECT
    ship_quarter,
    COUNT(*) as total_shipments,
    ROUND(AVG(actual_cost), 2) as avg_cost,
    ROUND(AVG(CASE WHEN on_time = 1 THEN 100.0 ELSE 0 END), 1) as on_time_pct,
    ROUND(SUM(cost_variance), 2) as total_overcharge
FROM shipments
GROUP BY ship_quarter
ORDER BY ship_quarter;

-- ─────────────────────────────────────────────────────
-- Query 5: Top 10 Busiest Lanes (Origin → Destination)
--
-- KEY INSIGHTS:
-- • Northeast → Northeast is busiest (786 shipments) and cheapest ($4.63)
-- • Northeast → West is most expensive lane ($12.07) and worst on-time (78.9%)
-- • Same-region shipments are always cheaper and more reliable
-- • Long-distance lanes are prime candidates for carrier switching
-- ─────────────────────────────────────────────────────
SELECT
    origin_region,
    destination_region,
    COUNT(*) as total_shipments,
    ROUND(AVG(actual_cost), 2) as avg_cost,
    ROUND(AVG(CASE WHEN on_time = 1 THEN 100.0 ELSE 0 END), 1) as on_time_pct
FROM shipments
GROUP BY origin_region, destination_region
ORDER BY total_shipments DESC
LIMIT 10;

-- ─────────────────────────────────────────────────────
-- Query 6: Cost and Performance by Carrier + Service Type
--
-- KEY INSIGHTS:
-- • FedEx Overnight ($14.90) is most expensive service across all carriers
-- • USPS First Class ($4.21) is cheapest but worst on-time (73.1%)
-- • FedEx Ground is the sweet spot — cheap ($5.83) with 88.6% on-time
-- • DHL eCommerce worth watching — cheap ($4.98) but only 78.5% on-time
-- ─────────────────────────────────────────────────────
SELECT
    carrier,
    service_type,
    COUNT(*) as total_shipments,
    ROUND(AVG(actual_cost), 2) as avg_cost,
    ROUND(AVG(CASE WHEN on_time = 1 THEN 100.0 ELSE 0 END), 1) as on_time_pct
FROM shipments
GROUP BY carrier, service_type
ORDER BY carrier, avg_cost DESC;

-- ─────────────────────────────────────────────────────
-- Query 7: Performance by Shipment Category
--
-- KEY INSIGHTS:
-- • Apparel is highest spend category ($18,704) — biggest shipping budget
-- • Medical Supplies has worst damage rate (1.8%) — critical risk flag!
-- • Electronics high damage rate (1.66%) — expensive items at risk
-- • Books & Media cheapest to ship ($7.25) with best on-time (85.8%)
-- ─────────────────────────────────────────────────────
SELECT
    shipment_category,
    COUNT(*) as total_shipments,
    ROUND(AVG(actual_cost), 2) as avg_cost,
    ROUND(SUM(actual_cost), 2) as total_spend,
    ROUND(AVG(CASE WHEN on_time = 1 THEN 100.0 ELSE 0 END), 1) as on_time_pct,
    ROUND(AVG(CASE WHEN damage_reported = 1 THEN 100.0 ELSE 0 END), 2) as damage_pct
FROM shipments
GROUP BY shipment_category
ORDER BY total_spend DESC;

-- ─────────────────────────────────────────────────────
-- Query 8: Carrier Performance by Quarter
--
-- KEY INSIGHTS:
-- • USPS Q4 on-time crashes to 67.3% — worst carrier/quarter combination!
-- • FedEx Q4 overcharges spike to $721 — highest of any carrier/quarter
-- • FedEx Q2/Q3 are their best months (91.9% and 92.3% on-time)
-- • DHL drops 11 points Q2→Q4 — biggest Q4 degradation after USPS
-- ─────────────────────────────────────────────────────
SELECT
    carrier,
    ship_quarter,
    COUNT(*) as total_shipments,
    ROUND(AVG(actual_cost), 2) as avg_cost,
    ROUND(AVG(CASE WHEN on_time = 1 THEN 100.0 ELSE 0 END), 1) as on_time_pct,
    ROUND(SUM(cost_variance), 2) as total_overcharge
FROM shipments
GROUP BY carrier, ship_quarter
ORDER BY carrier, ship_quarter;

-- ─────────────────────────────────────────────────────
-- Query 9: Most Expensive Carrier-Lane Combinations
--
-- KEY INSIGHTS:
-- • FedEx Southwest → Northeast is most expensive lane ($20.86)
-- • UPS West → Northeast ($15.31) beats DHL same lane on on-time (88.6% vs 74.8%)
-- • DHL appears 3x in top 10 despite being "cheaper" — long distance hurts them
-- • Opportunity: switch some FedEx long-distance lanes to UPS for better value
-- ─────────────────────────────────────────────────────
SELECT
    carrier,
    origin_region,
    destination_region,
    COUNT(*) as total_shipments,
    ROUND(AVG(actual_cost), 2) as avg_cost,
    ROUND(AVG(CASE WHEN on_time = 1 THEN 100.0 ELSE 0 END), 1) as on_time_pct
FROM shipments
GROUP BY carrier, origin_region, destination_region
HAVING total_shipments >= 20
ORDER BY avg_cost DESC
LIMIT 10;

-- ─────────────────────────────────────────────────────
-- Query 10: Monthly Trends
--
-- KEY INSIGHTS:
-- • October, November, December volume jumps to 1,000+ vs ~750 average
-- • On-time drops sharply from 84-88% Jan-Sep to 76% Oct-Dec
-- • October overcharges spike to $701 — single worst month of the year
-- • May and July surprisingly expensive ($9.27, $9.40) — worth monitoring
-- ─────────────────────────────────────────────────────
SELECT
    ship_month,
    COUNT(*) as total_shipments,
    ROUND(AVG(actual_cost), 2) as avg_cost,
    ROUND(AVG(CASE WHEN on_time = 1 THEN 100.0 ELSE 0 END), 1) as on_time_pct,
    ROUND(SUM(actual_cost), 2) as total_spend,
    ROUND(SUM(cost_variance), 2) as total_overcharge
FROM shipments
GROUP BY ship_month
ORDER BY ship_month;

-- ─────────────────────────────────────────────────────
-- Query 11: Damage Analysis by Carrier
--
-- KEY INSIGHTS:
-- • USPS has worst damage rate (2.24%) — nearly double FedEx's 1.13%
-- • UPS has highest total cost of damaged shipments ($408)
-- • FedEx has best damage rate (1.13%) — another point in their favor
-- • 142 total damaged shipments across all carriers — real operational risk
-- ─────────────────────────────────────────────────────
SELECT
    carrier,
    COUNT(*) as total_shipments,
    ROUND(AVG(CASE WHEN damage_reported = 1 THEN 100.0 ELSE 0 END), 2) as damage_pct,
    SUM(CASE WHEN damage_reported = 1 THEN 1 ELSE 0 END) as total_damaged,
    ROUND(AVG(CASE WHEN damage_reported = 1 THEN actual_cost ELSE 0 END), 2) as avg_cost_damaged,
    ROUND(SUM(CASE WHEN damage_reported = 1 THEN actual_cost ELSE 0 END), 2) as total_cost_damaged
FROM shipments
GROUP BY carrier
ORDER BY damage_pct DESC;

-- ─────────────────────────────────────────────────────
-- Query 12: Cost Savings Opportunities
--
-- KEY INSIGHTS:
-- • DHL Overnight West → Northeast ($29.39, 71% on-time) — worst value, switch immediately!
-- • FedEx Overnight Southeast → West has highest overcharge ($95.60) — biggest savings target
-- • All 15 flagged routes are HIGH PRIORITY — urgent review needed
-- • Long-distance Overnight routes consistently bleed money AND underperform
-- ─────────────────────────────────────────────────────
SELECT
    carrier,
    service_type,
    origin_region,
    destination_region,
    COUNT(*) as total_shipments,
    ROUND(AVG(actual_cost), 2) as avg_actual_cost,
    ROUND(AVG(quoted_cost), 2) as avg_quoted_cost,
    ROUND(SUM(cost_variance), 2) as total_overcharge,
    ROUND(AVG(CASE WHEN on_time = 1 THEN 100.0 ELSE 0 END), 1) as on_time_pct,
    CASE
        WHEN AVG(actual_cost) > 15 AND
             AVG(CASE WHEN on_time = 1 THEN 100.0 ELSE 0 END) < 85
             THEN 'HIGH PRIORITY — Review carrier'
        WHEN AVG(actual_cost) > 10 AND
             AVG(CASE WHEN on_time = 1 THEN 100.0 ELSE 0 END) < 80
             THEN 'MEDIUM PRIORITY — Monitor closely'
        ELSE 'OK'
    END as savings_opportunity
FROM shipments
GROUP BY carrier, service_type, origin_region, destination_region
HAVING total_shipments >= 15
   AND savings_opportunity != 'OK'
ORDER BY total_overcharge DESC
LIMIT 15;
