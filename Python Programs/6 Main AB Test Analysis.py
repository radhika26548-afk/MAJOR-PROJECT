import pandas as pd
import numpy as np
from scipy.stats import chi2_contingency, ttest_ind

print("MAIN A/B TEST ANALYSIS")

df = pd.read_csv(
    r'C:\Users\dell\Downloads\Telegram Desktop\archive\A_B_testing_dataset.csv'
)

control_df = df[df['ad_variation'] == 'Control_A']
variant_df = df[df['ad_variation'] == 'Variation_B']

print(f"Control_A   : {len(control_df)} campaigns")
print(f"Variation_B : {len(variant_df)} campaigns")
print(f"Total       : {len(df)} campaigns")

print("\nPERFORMANCE SUMMARY")

print(f"{'Metric':<25} {'Control_A':<15} {'Variation_B':<15} {'Difference':<15} {'Improvement':<15}")
print("-" * 90)

metrics = [
    ('Avg CVR', 'facebook_conversion_rate', 'mean', '%', 2),
    ('Avg CTR', 'facebook_ctr', 'mean', '%', 2),
    ('Avg CPC', 'facebook_cost_per_click', 'mean', '$', 2),
    ('Total Conversions', 'facebook_ad_conversions', 'sum', '', 0),
    ('Total Spend', 'facebook_cost_per_ad', 'sum', '$', 0),
    ('Total Clicks', 'facebook_ad_clicks', 'sum', '', 0)
]

summary_rows = []

for name, col, agg, unit, dec in metrics:
    if agg == 'mean':
        c_val = control_df[col].mean()
        v_val = variant_df[col].mean()
    else:
        c_val = control_df[col].sum()
        v_val = variant_df[col].sum()

    diff = v_val - c_val
    improvement = ((v_val / c_val) - 1) * 100 if c_val != 0 else 0

    def fmt(val):
        if unit == '%':
            return f"{val:.{dec}f}%"
        if unit == '$':
            return f"${val:,.{dec}f}"
        return f"{val:,.{dec}f}"

    print(f"{name:<25} {fmt(c_val):<15} {fmt(v_val):<15} {fmt(diff):<15} {improvement:+.1f}%")

    summary_rows.append([name, c_val, v_val, diff, improvement])

control_conv = control_df['facebook_ad_conversions'].sum()
variant_conv = variant_df['facebook_ad_conversions'].sum()

control_cpa = (
    control_df['facebook_cost_per_ad'].sum() / control_conv
    if control_conv > 0 else np.nan
)
variant_cpa = (
    variant_df['facebook_cost_per_ad'].sum() / variant_conv
    if variant_conv > 0 else np.nan
)

cpa_improvement = (
    ((control_cpa / variant_cpa) - 1) * 100
    if pd.notna(control_cpa) and pd.notna(variant_cpa) else np.nan
)

print("\n COST PER ACQUISITION (CPA)")

print(f"Control_A   : ${control_cpa:.2f}")
print(f"Variation_B : ${variant_cpa:.2f}")
print(f"Improvement : {cpa_improvement:+.1f}%")

print("\n STATISTICAL SIGNIFICANCE TESTS")


control_clicks = control_df['facebook_ad_clicks'].sum()
variant_clicks = variant_df['facebook_ad_clicks'].sum()

contingency = [
    [control_conv, max(control_clicks - control_conv, 0)],
    [variant_conv, max(variant_clicks - variant_conv, 0)]
]

chi2, p_chi, dof, _ = chi2_contingency(contingency)

print("Chi-Square Test (Conversion Proportions)")
print(f"  • Chi² statistic : {chi2:.4f}")
print(f"  • P-value        : {p_chi:.6f}")
print(f"  • Significant    : {'YES' if p_chi < 0.05 else 'NO'}")

control_rates = control_df['facebook_conversion_rate']
variant_rates = variant_df['facebook_conversion_rate']

t_stat, p_ttest = ttest_ind(control_rates, variant_rates, equal_var=False)

print("\nT-Test (Conversion Rates)")
print(f"  • T-statistic : {t_stat:.4f}")
print(f"  • P-value     : {p_ttest:.6f}")
print(f"  • Significant : {'YES' if p_ttest < 0.05 else 'NO'}")

print("\n BUSINESS IMPACT ANALYSIS")

avg_order_value = 25 

control_revenue = control_conv * avg_order_value
variant_revenue = variant_conv * avg_order_value

control_profit = control_revenue - control_df['facebook_cost_per_ad'].sum()
variant_profit = variant_revenue - variant_df['facebook_cost_per_ad'].sum()

control_roi = (
    (control_profit / control_df['facebook_cost_per_ad'].sum()) * 100
    if control_df['facebook_cost_per_ad'].sum() > 0 else 0
)
variant_roi = (
    (variant_profit / variant_df['facebook_cost_per_ad'].sum()) * 100
    if variant_df['facebook_cost_per_ad'].sum() > 0 else 0
)

print(f"Revenue Difference : ${variant_revenue - control_revenue:,.2f}")
print(f"Profit Difference  : ${variant_profit - control_profit:,.2f}")
print(f"ROI Improvement    : {variant_roi - control_roi:.1f} pts")
summary_rows.append(['Cost Per Acquisition', control_cpa, variant_cpa,
                     variant_cpa - control_cpa, cpa_improvement])

results_df = pd.DataFrame(
    summary_rows,
    columns=['Metric', 'Control_A', 'Variation_B', 'Difference', 'Improvement_%']
)

results_df.to_csv('main_ab_test_results.csv', index=False)