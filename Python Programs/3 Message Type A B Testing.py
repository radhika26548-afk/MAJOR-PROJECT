import pandas as pd
from scipy.stats import ttest_ind

print("MESSAGE TYPE A/B TESTING")

df = pd.read_csv(
    r"C:\Users\dell\Downloads\Telegram Desktop\archive\A_B_testing_dataset.csv"
)

message_stats = df.groupby('primary_message').agg({
    'facebook_conversion_rate': ['mean', 'std', 'count'],
    'facebook_ctr': 'mean',
    'facebook_cost_per_click': 'mean',
    'facebook_ad_conversions': 'sum',
    'facebook_cost_per_ad': 'sum'
}).round(3)

message_stats.columns = [
    '_'.join(col).strip() if isinstance(col, tuple) else col
    for col in message_stats.columns
]


message_stats['cost_per_acquisition'] = (
    message_stats['facebook_cost_per_ad_sum'] /
    message_stats['facebook_ad_conversions_sum']
)

message_stats = message_stats.sort_values(
    by='facebook_conversion_rate_mean',
    ascending=False
)

print("\nMESSAGE TYPE PERFORMANCE RANKING")
print("-" * 90)
print(f"{'Message Type':<25} {'Avg CVR':<10} {'Avg CTR':<10} "
      f"{'CPA':<10} {'Total Conv.':<12}")
print("-" * 90)

for idx, row in message_stats.iterrows():
    print(f"{idx:<25} "
          f"{row['facebook_conversion_rate_mean']:<10.2f}% "
          f"{row['facebook_ctr_mean']:<10.2f}% "
          f"${row['cost_per_acquisition']:<10.2f} "
          f"{int(row['facebook_ad_conversions_sum']):<12}")


best_message = message_stats.index[0]
worst_message = message_stats.index[-1]

best_data = df[df['primary_message'] == best_message]['facebook_conversion_rate']
worst_data = df[df['primary_message'] == worst_message]['facebook_conversion_rate']

t_stat, p_val = ttest_ind(best_data, worst_data, equal_var=False)

print("\n📊 STATISTICAL COMPARISON: BEST vs WORST")
print("-" * 80)
print(f"Best Message : {best_message}")
print(f"  • Avg CVR      : {best_data.mean():.2f}%")
print(f"  • Sample size  : {len(best_data)} campaigns")

print(f"\nWorst Message: {worst_message}")
print(f"  • Avg CVR      : {worst_data.mean():.2f}%")
print(f"  • Sample size  : {len(worst_data)} campaigns")

print(f"\nComparison:")
print(f"  • Difference  : {best_data.mean() - worst_data.mean():.2f}% points")
print(f"  • Improvement : {((best_data.mean() / worst_data.mean()) - 1) * 100:.1f}%")
print(f"  • T-statistic : {t_stat:.4f}")
print(f"  • P-value     : {p_val:.6f}")
print(f"  • Significant : {'YES' if p_val < 0.05 else 'NO'}")

ingredient = df[df['primary_message'] == 'Ingredient_Focused']
urgency = df[df['primary_message'] == 'Urgency_Offer']

t_stat2, p_val2 = ttest_ind(
    ingredient['facebook_conversion_rate'],
    urgency['facebook_conversion_rate'],
    equal_var=False
)

print("\n STRATEGIC COMPARISON: Ingredient vs Urgency")
print("-" * 80)
print("Ingredient_Focused:")
print(f"  • Avg CVR: {ingredient['facebook_conversion_rate'].mean():.2f}%")
print(f"  • Avg CTR: {ingredient['facebook_ctr'].mean():.2f}%")

print("\nUrgency_Offer:")
print(f"  • Avg CVR: {urgency['facebook_conversion_rate'].mean():.2f}%")
print(f"  • Avg CTR: {urgency['facebook_ctr'].mean():.2f}%")

output_path = r"C:\Users\dell\Downloads\Telegram Desktop\archive\message_type_analysis.csv"
message_stats.to_csv(output_path)
