import pandas as pd
import numpy as np
from scipy.stats import f_oneway, ttest_ind


print("CREATIVE TYPE A/B TESTING")


df = pd.read_csv(
    r"C:\Users\dell\Downloads\Telegram Desktop\archive\A_B_testing_dataset.csv"
)

creative_stats = df.groupby('creative_type').agg({
    'facebook_conversion_rate': ['mean', 'std', 'count'],
    'facebook_ctr': 'mean',
    'facebook_cost_per_click': 'mean',
    'facebook_ad_conversions': 'sum',
    'facebook_cost_per_ad': 'sum'
}).round(3)


creative_stats.columns = [
    '_'.join(col).strip() if isinstance(col, tuple) else col
    for col in creative_stats.columns
]


creative_stats['cost_per_acquisition'] = (
    creative_stats['facebook_cost_per_ad_sum'] /
    creative_stats['facebook_ad_conversions_sum']
)


print("\n📊 CREATIVE TYPE PERFORMANCE COMPARISON")
print("-" * 90)
print(f"{'Creative Type':<20} {'Avg CVR':<10} {'Count':<10} "
      f"{'Avg CTR':<10} {'Avg CPC':<10} {'CPA':<10}")
print("-" * 90)

for idx, row in creative_stats.iterrows():
    print(f"{idx:<20} "
          f"{row['facebook_conversion_rate_mean']:<10.2f}% "
          f"{int(row['facebook_conversion_rate_count']):<10} "
          f"{row['facebook_ctr_mean']:<10.2f}% "
          f"${row['facebook_cost_per_click_mean']:<10.2f} "
          f"${row['cost_per_acquisition']:<10.2f}")


print("\n📊 STATISTICAL TESTS")
print("-" * 80)

# ANOVA TEST
creative_groups = []
for creative in df['creative_type'].unique():
    group_data = df[df['creative_type'] == creative]['facebook_conversion_rate']
    creative_groups.append(group_data)
    print(f"  • {creative}: {group_data.mean():.2f}% CVR (n={len(group_data)})")

f_stat, p_value = f_oneway(*creative_groups)

print("\nANOVA TEST RESULTS")
print(f"  • F-statistic : {f_stat:.4f}")
print(f"  • P-value     : {p_value:.6f}")
print(f"  • Conclusion  : "
      f"{'Significant differences exist' if p_value < 0.05 else 'No significant differences'}")


carousel = df[df['creative_type'] == 'Carousel_Image']['facebook_conversion_rate']
static = df[df['creative_type'] == 'Static_Image']['facebook_conversion_rate']

t_stat, p_val = ttest_ind(carousel, static, equal_var=False)

print("\nA/B TEST: Carousel_Image vs Static_Image")
print(f"  • Carousel CVR      : {carousel.mean():.2f}%")
print(f"  • Static CVR        : {static.mean():.2f}%")
print(f"  • Difference        : {carousel.mean() - static.mean():.2f}% points")
print(f"  • Improvement       : {((carousel.mean() / static.mean()) - 1) * 100:.1f}%")
print(f"  • T-statistic       : {t_stat:.4f}")
print(f"  • P-value           : {p_val:.6f}")
print(f"  • Statistically Sig : {'YES' if p_val < 0.05 else 'NO'}")


best_creative = creative_stats['facebook_conversion_rate_mean'].idxmax()
best_cvr = creative_stats.loc[best_creative, 'facebook_conversion_rate_mean']


output_path = r"C:\Users\dell\Downloads\Telegram Desktop\archive\creative_type_analysis.csv"
creative_stats.to_csv(output_path)
