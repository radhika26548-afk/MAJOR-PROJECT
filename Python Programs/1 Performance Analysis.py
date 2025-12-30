import pandas as pd
import numpy as np

print("OVERALL PERFORMANCE ANALYSIS")

df = pd.read_csv(r'C:\Users\dell\Downloads\Telegram Desktop\archive\A_B_testing_dataset.csv')

df['date_of_campaign'] = pd.to_datetime(df['date_of_campaign'], format='%d-%m-%Y')

print("\n 1.1 BASIC DATASET INFO:")

print(f"Total campaigns analyzed: {len(df):,}")
print(f"Date range: {df['date_of_campaign'].min().date()} to {df['date_of_campaign'].max().date()}")
print(f"Total ad views: {df['facebook_ad_views'].sum():,}")
print(f"Total clicks: {df['facebook_ad_clicks'].sum():,}")
print(f"Total conversions: {df['facebook_ad_conversions'].sum():,}")
print(f"Total ad spend: ${df['facebook_cost_per_ad'].sum():,.2f}")

print("\n KEY PERFORMANCE METRICS:")
total_clicks = df['facebook_ad_clicks'].sum()
total_views = df['facebook_ad_views'].sum()
total_conversions = df['facebook_ad_conversions'].sum()
total_cost = df['facebook_cost_per_ad'].sum()

overall_ctr = (total_clicks / total_views) * 100
overall_cvr = (total_conversions / total_clicks) * 100
overall_cpc = total_cost / total_clicks
overall_cpa = total_cost / total_conversions

print(f"Overall CTR: {overall_ctr:.2f}%")
print(f"Overall Conversion Rate: {overall_cvr:.2f}%")
print(f"Overall Cost Per Click: ${overall_cpc:.2f}")
print(f"Overall Cost Per Acquisition: ${overall_cpa:.2f}")

print("\n PERFORMANCE RANGES:")
print(f"CTR Range: {df['facebook_ctr'].min():.2f}% to {df['facebook_ctr'].max():.2f}%")
print(f"Conversion Rate Range: {df['facebook_conversion_rate'].min():.2f}% to {df['facebook_conversion_rate'].max():.2f}%")
print(f"CPC Range: ${df['facebook_cost_per_click'].min():.2f} to ${df['facebook_cost_per_click'].max():.2f}")

print("\n CAMPAIGN DISTRIBUTION:")
print(f"A/B Test Variations:")
print(f"  • Control_A: {len(df[df['ad_variation']=='Control_A'])} campaigns")
print(f"  • Variation_B: {len(df[df['ad_variation']=='Variation_B'])} campaigns")

print(f"\nCreative Type Distribution:")
for creative in df['creative_type'].unique():
    count = len(df[df['creative_type']==creative])
    percentage = (count/len(df))*100
    print(f"  • {creative}: {count} campaigns ({percentage:.1f}%)")

print(f"\nTarget Audience Distribution:")
for audience in df['target_audience'].unique():
    count = len(df[df['target_audience']==audience])
    percentage = (count/len(df))*100
    print(f"  • {audience}: {count} campaigns ({percentage:.1f}%)")

summary_data = {
    'Metric': [
        'Total Campaigns', 'Total Ad Views', 'Total Clicks', 'Total Conversions',
        'Total Spend', 'Overall CTR', 'Overall Conversion Rate',
        'Average CPC', 'Average CPA'
    ],
    'Value': [
        len(df),
        f"{total_views:,}",
        f"{total_clicks:,}",
        f"{total_conversions:,}",
        f"${total_cost:,.2f}",
        f"{overall_ctr:.2f}%",
        f"{overall_cvr:.2f}%",
        f"${overall_cpc:.2f}",
        f"${overall_cpa:.2f}"
    ]
}

summary_df = pd.DataFrame(summary_data)
summary_df.to_csv(r'C:\Users\dell\Downloads\Telegram Desktop\archive\overall_performance_summary.csv', index=False)
