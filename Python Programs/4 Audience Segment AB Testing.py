import pandas as pd
from scipy.stats import ttest_ind

print("AUDIENCE SEGMENT A/B TESTING")

df = pd.read_csv(
    r"C:\Users\dell\Downloads\Telegram Desktop\archive\A_B_testing_dataset.csv"
)

print("Analyzing Audience Segment Performance...")

audience_stats = df.groupby('target_audience').agg({
    'facebook_conversion_rate': ['mean', 'std', 'count'],
    'facebook_ctr': 'mean',
    'facebook_cost_per_click': 'mean',
    'facebook_ad_conversions': 'sum',
    'facebook_cost_per_ad': 'sum'
}).round(3)

audience_stats.columns = [
    '_'.join(col).strip() if isinstance(col, tuple) else col
    for col in audience_stats.columns
]

audience_stats['cost_per_acquisition'] = (
    audience_stats['facebook_cost_per_ad_sum'] /
    audience_stats['facebook_ad_conversions_sum']
)

print("\n AUDIENCE SEGMENT PERFORMANCE")
print("-" * 100)
print(f"{'Audience':<25} {'Avg CVR':<10} {'Avg CTR':<10} "
      f"{'Avg CPC':<10} {'CPA':<10} {'Conv/1000 views':<18}")
print("-" * 100)

for audience, row in audience_stats.iterrows():
    audience_df = df[df['target_audience'] == audience]

    conv_per_1000 = (
        audience_df['facebook_ad_conversions'].sum() /
        audience_df['facebook_ad_views'].sum()
    ) * 1000

    print(f"{audience:<25} "
          f"{row['facebook_conversion_rate_mean']:<10.2f}% "
          f"{row['facebook_ctr_mean']:<10.2f}% "
          f"${row['facebook_cost_per_click_mean']:<10.2f} "
          f"${row['cost_per_acquisition']:<10.2f} "
          f"{conv_per_1000:<18.2f}")

retargeting = df[df['target_audience'] == 'Retargeting']
cold = df[df['target_audience'] == 'Cold_Audience']

t_stat, p_val = ttest_ind(
    retargeting['facebook_conversion_rate'],
    cold['facebook_conversion_rate'],
    equal_var=False
)

print("\nA/B TEST: Retargeting vs Cold Audience")
print("-" * 80)

print("Retargeting Audience:")
print(f"  • Avg CVR : {retargeting['facebook_conversion_rate'].mean():.2f}%")
print(f"  • Avg CPC : ${retargeting['facebook_cost_per_click'].mean():.2f}")
print(f"  • CPA     : ${audience_stats.loc['Retargeting', 'cost_per_acquisition']:.2f}")

print("\nCold Audience:")
print(f"  • Avg CVR : {cold['facebook_conversion_rate'].mean():.2f}%")
print(f"  • Avg CPC : ${cold['facebook_cost_per_click'].mean():.2f}")
print(f"  • CPA     : ${audience_stats.loc['Cold_Audience', 'cost_per_acquisition']:.2f}")

print("\nComparison:")
print(f"  • CVR Improvement : "
      f"{(retargeting['facebook_conversion_rate'].mean() / cold['facebook_conversion_rate'].mean() - 1) * 100:.1f}%")
print(f"  • CPA Improvement : "
      f"{(audience_stats.loc['Cold_Audience', 'cost_per_acquisition'] / audience_stats.loc['Retargeting', 'cost_per_acquisition'] - 1) * 100:.1f}%")
print(f"  • T-statistic     : {t_stat:.4f}")
print(f"  • P-value         : {p_val:.6f}")
print(f"  • Significant     : {'YES' if p_val < 0.05 else 'NO'}")

print("\n ROI ANALYSIS: Audience Efficiency")
print("-" * 80)

avg_order_value = 25  # Assumption

for audience, row in audience_stats.iterrows():
    cpa = row['cost_per_acquisition']
    roi = ((avg_order_value - cpa) / cpa) * 100
    print(f"{audience:<25} CPA: ${cpa:<8.2f} ROI: {roi:<8.1f}%")

output_path = r"C:\Users\dell\Downloads\Telegram Desktop\archive\audience_segment_analysis.csv"
audience_stats.to_csv(output_path)
