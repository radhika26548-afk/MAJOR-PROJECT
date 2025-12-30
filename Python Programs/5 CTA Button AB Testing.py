import pandas as pd
from scipy.stats import ttest_ind
print("PROGRAM 5: CTA BUTTON A/B TESTING")

df = pd.read_csv(
    r"C:\Users\dell\Downloads\Telegram Desktop\archive\A_B_testing_dataset.csv"
)

print("Analyzing CTA Button Performance...")

cta_stats = df.groupby('cta_button').agg({
    'facebook_conversion_rate': ['mean', 'std', 'count'],
    'facebook_ctr': 'mean',
    'facebook_cost_per_click': 'mean',
    'facebook_ad_conversions': 'sum',
    'facebook_cost_per_ad': 'sum'
}).round(3)

cta_stats.columns = [
    '_'.join(col).strip() if isinstance(col, tuple) else col
    for col in cta_stats.columns
]

cta_stats['cost_per_acquisition'] = (
    cta_stats['facebook_cost_per_ad_sum'] /
    cta_stats['facebook_ad_conversions_sum']
)

cta_stats = cta_stats.sort_values(
    by='facebook_conversion_rate_mean',
    ascending=False
)

print("\n CTA BUTTON PERFORMANCE")
print("-" * 110)
print(f"{'CTA Button':<15} {'Avg CVR':<10} {'Avg CTR':<10} "
      f"{'CPA':<10} {'Intent Level':<15} {'Best Use Case':<30}")
print("-" * 110)

cta_info = {
    'Shop_Now': {'intent': 'HIGH', 'use_case': 'Bottom-funnel, product purchase'},
    'Get_Discount': {'intent': 'MEDIUM-HIGH', 'use_case': 'Promotions & offers'},
    'Sign_Up': {'intent': 'MEDIUM', 'use_case': 'Leads & newsletter'},
    'Learn_More': {'intent': 'LOW', 'use_case': 'Top-funnel education'}
}

for cta, row in cta_stats.iterrows():
    info = cta_info.get(cta, {'intent': 'N/A', 'use_case': 'N/A'})

    print(f"{cta:<15} "
          f"{row['facebook_conversion_rate_mean']:<10.2f}% "
          f"{row['facebook_ctr_mean']:<10.2f}% "
          f"${row['cost_per_acquisition']:<10.2f} "
          f"{info['intent']:<15} "
          f"{info['use_case']:<30}")

shop_now = df[df['cta_button'] == 'Shop_Now']
learn_more = df[df['cta_button'] == 'Learn_More']

t_stat, p_val = ttest_ind(
    shop_now['facebook_conversion_rate'],
    learn_more['facebook_conversion_rate'],
    equal_var=False
)

print("\nA/B TEST: High Intent vs Low Intent CTA")
print("-" * 80)

print("Shop_Now (High Intent):")
print(f"  • Avg CVR : {shop_now['facebook_conversion_rate'].mean():.2f}%")
print(f"  • Avg CTR : {shop_now['facebook_ctr'].mean():.2f}%")
print(f"  • CPA     : ${cta_stats.loc['Shop_Now', 'cost_per_acquisition']:.2f}")

print("\nLearn_More (Low Intent):")
print(f"  • Avg CVR : {learn_more['facebook_conversion_rate'].mean():.2f}%")
print(f"  • Avg CTR : {learn_more['facebook_ctr'].mean():.2f}%")
print(f"  • CPA     : ${cta_stats.loc['Learn_More', 'cost_per_acquisition']:.2f}")

print("\nComparison:")
print(f"  • CVR Difference  : {shop_now['facebook_conversion_rate'].mean() - learn_more['facebook_conversion_rate'].mean():.2f}% points")
print(f"  • CTR Difference  : {learn_more['facebook_ctr'].mean() - shop_now['facebook_ctr'].mean():.2f}% points")
print(f"  • CPA Improvement : "
      f"{(cta_stats.loc['Learn_More', 'cost_per_acquisition'] / cta_stats.loc['Shop_Now', 'cost_per_acquisition'] - 1) * 100:.1f}%")
print(f"  • T-statistic     : {t_stat:.4f}")
print(f"  • P-value         : {p_val:.6f}")

print("\n CONVERSION FUNNEL ANALYSIS")
print("-" * 80)

for cta, _ in cta_stats.iterrows():
    cta_df = df[df['cta_button'] == cta]

    views = cta_df['facebook_ad_views'].sum()
    clicks = cta_df['facebook_ad_clicks'].sum()
    conversions = cta_df['facebook_ad_conversions'].sum()

    view_to_click = (clicks / views) * 100
    click_to_conversion = (conversions / clicks) * 100
    view_to_conversion = (conversions / views) * 100

    print(f"\n{cta}:")
    print(f"  • View → Click       : {view_to_click:.2f}%")
    print(f"  • Click → Conversion : {click_to_conversion:.2f}%")
    print(f"  • View → Conversion  : {view_to_conversion:.2f}%")

output_path = r"C:\Users\dell\Downloads\Telegram Desktop\archive\cta_button_analysis.csv"
cta_stats.to_csv(output_path)
