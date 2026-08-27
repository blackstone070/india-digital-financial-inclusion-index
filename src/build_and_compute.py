import os
import json
import pandas as pd
import numpy as np
from scipy import stats

base_dir = r"C:\Users\Devesh Joshi\.gemini\antigravity\scratch\india-dfi-index"
data_dir = os.path.join(base_dir, "data")
out_dir = os.path.join(base_dir, "output")
artifact_out_dir = r"C:\Users\Devesh Joshi\.gemini\antigravity\brain\05e75870-36c5-4789-8d02-701e2b8d7506\scratch\output"

os.makedirs(data_dir, exist_ok=True)
os.makedirs(out_dir, exist_ok=True)
os.makedirs(artifact_out_dir, exist_ok=True)

raw_data = [
    {"state_name": "Andaman and Nicobar Islands", "state_code": "AN", "region": "UT", "bank_account_pct": 96.5, "branch_bc_density": 88.4, "digital_payment_pct": 46.2, "credit_deposit_ratio": 48.5, "formal_credit_penetration": 34.2, "wireless_broadband_density": 78.2, "financial_literacy_pct": 32.4, "nsdp_per_capita_inr": 245000},
    {"state_name": "Andhra Pradesh", "state_code": "AP", "region": "South", "bank_account_pct": 94.2, "branch_bc_density": 96.8, "digital_payment_pct": 58.4, "credit_deposit_ratio": 104.2, "formal_credit_penetration": 56.8, "wireless_broadband_density": 76.5, "financial_literacy_pct": 33.8, "nsdp_per_capita_inr": 219518},
    {"state_name": "Arunachal Pradesh", "state_code": "AR", "region": "North-East", "bank_account_pct": 78.4, "branch_bc_density": 42.6, "digital_payment_pct": 26.5, "credit_deposit_ratio": 34.8, "formal_credit_penetration": 18.4, "wireless_broadband_density": 56.2, "financial_literacy_pct": 19.5, "nsdp_per_capita_inr": 198000},
    {"state_name": "Assam", "state_code": "AS", "region": "North-East", "bank_account_pct": 82.5, "branch_bc_density": 46.8, "digital_payment_pct": 28.4, "credit_deposit_ratio": 56.2, "formal_credit_penetration": 22.1, "wireless_broadband_density": 51.8, "financial_literacy_pct": 21.2, "nsdp_per_capita_inr": 118500},
    {"state_name": "Bihar", "state_code": "BR", "region": "East", "bank_account_pct": 76.8, "branch_bc_density": 29.4, "digital_payment_pct": 21.5, "credit_deposit_ratio": 48.2, "formal_credit_penetration": 15.2, "wireless_broadband_density": 43.2, "financial_literacy_pct": 18.4, "nsdp_per_capita_inr": 54111},
    {"state_name": "Chandigarh", "state_code": "CH", "region": "UT", "bank_account_pct": 97.2, "branch_bc_density": 128.5, "digital_payment_pct": 72.4, "credit_deposit_ratio": 98.6, "formal_credit_penetration": 51.4, "wireless_broadband_density": 168.4, "financial_literacy_pct": 44.2, "nsdp_per_capita_inr": 395000},
    {"state_name": "Chhattisgarh", "state_code": "CT", "region": "Central", "bank_account_pct": 84.6, "branch_bc_density": 52.4, "digital_payment_pct": 32.8, "credit_deposit_ratio": 61.4, "formal_credit_penetration": 26.5, "wireless_broadband_density": 58.4, "financial_literacy_pct": 23.6, "nsdp_per_capita_inr": 133897},
    {"state_name": "Dadra and Nagar Haveli and Daman and Diu", "state_code": "DNHDD", "region": "UT", "bank_account_pct": 91.8, "branch_bc_density": 72.1, "digital_payment_pct": 52.4, "credit_deposit_ratio": 62.8, "formal_credit_penetration": 36.5, "wireless_broadband_density": 82.4, "financial_literacy_pct": 31.5, "nsdp_per_capita_inr": 310000},
    {"state_name": "Delhi", "state_code": "DL", "region": "UT", "bank_account_pct": 96.8, "branch_bc_density": 118.2, "digital_payment_pct": 76.8, "credit_deposit_ratio": 92.4, "formal_credit_penetration": 54.2, "wireless_broadband_density": 176.5, "financial_literacy_pct": 46.8, "nsdp_per_capita_inr": 444768},
    {"state_name": "Goa", "state_code": "GA", "region": "West", "bank_account_pct": 99.2, "branch_bc_density": 138.6, "digital_payment_pct": 74.5, "credit_deposit_ratio": 48.2, "formal_credit_penetration": 49.8, "wireless_broadband_density": 162.1, "financial_literacy_pct": 47.5, "nsdp_per_capita_inr": 472070},
    {"state_name": "Gujarat", "state_code": "GJ", "region": "West", "bank_account_pct": 90.2, "branch_bc_density": 74.5, "digital_payment_pct": 51.2, "credit_deposit_ratio": 78.4, "formal_credit_penetration": 42.8, "wireless_broadband_density": 84.6, "financial_literacy_pct": 35.2, "nsdp_per_capita_inr": 276722},
    {"state_name": "Haryana", "state_code": "HR", "region": "North", "bank_account_pct": 92.8, "branch_bc_density": 86.4, "digital_payment_pct": 56.8, "credit_deposit_ratio": 76.8, "formal_credit_penetration": 46.2, "wireless_broadband_density": 94.8, "financial_literacy_pct": 36.8, "nsdp_per_capita_inr": 296685},
    {"state_name": "Himachal Pradesh", "state_code": "HP", "region": "North", "bank_account_pct": 95.4, "branch_bc_density": 124.2, "digital_payment_pct": 54.2, "credit_deposit_ratio": 49.6, "formal_credit_penetration": 44.8, "wireless_broadband_density": 98.6, "financial_literacy_pct": 42.1, "nsdp_per_capita_inr": 222227},
    {"state_name": "Jammu and Kashmir", "state_code": "JK", "region": "North", "bank_account_pct": 89.5, "branch_bc_density": 78.6, "digital_payment_pct": 41.2, "credit_deposit_ratio": 63.5, "formal_credit_penetration": 31.4, "wireless_broadband_density": 72.4, "financial_literacy_pct": 27.5, "nsdp_per_capita_inr": 142000},
    {"state_name": "Jharkhand", "state_code": "JH", "region": "East", "bank_account_pct": 79.2, "branch_bc_density": 34.2, "digital_payment_pct": 24.6, "credit_deposit_ratio": 42.8, "formal_credit_penetration": 18.6, "wireless_broadband_density": 49.8, "financial_literacy_pct": 19.2, "nsdp_per_capita_inr": 86060},
    {"state_name": "Karnataka", "state_code": "KA", "region": "South", "bank_account_pct": 94.8, "branch_bc_density": 92.4, "digital_payment_pct": 66.5, "credit_deposit_ratio": 84.2, "formal_credit_penetration": 52.6, "wireless_broadband_density": 89.4, "financial_literacy_pct": 38.4, "nsdp_per_capita_inr": 301644},
    {"state_name": "Kerala", "state_code": "KL", "region": "South", "bank_account_pct": 99.6, "branch_bc_density": 134.8, "digital_payment_pct": 68.2, "credit_deposit_ratio": 68.4, "formal_credit_penetration": 58.4, "wireless_broadband_density": 104.2, "financial_literacy_pct": 48.6, "nsdp_per_capita_inr": 263901},
    {"state_name": "Ladakh", "state_code": "LA", "region": "UT", "bank_account_pct": 88.2, "branch_bc_density": 68.5, "digital_payment_pct": 38.4, "credit_deposit_ratio": 44.2, "formal_credit_penetration": 28.2, "wireless_broadband_density": 64.8, "financial_literacy_pct": 26.2, "nsdp_per_capita_inr": 158000},
    {"state_name": "Lakshadweep", "state_code": "LD", "region": "UT", "bank_account_pct": 95.8, "branch_bc_density": 74.2, "digital_payment_pct": 42.8, "credit_deposit_ratio": 36.4, "formal_credit_penetration": 29.5, "wireless_broadband_density": 71.2, "financial_literacy_pct": 33.4, "nsdp_per_capita_inr": 185000},
    {"state_name": "Madhya Pradesh", "state_code": "MP", "region": "Central", "bank_account_pct": 82.1, "branch_bc_density": 44.6, "digital_payment_pct": 33.4, "credit_deposit_ratio": 69.5, "formal_credit_penetration": 28.4, "wireless_broadband_density": 57.2, "financial_literacy_pct": 24.1, "nsdp_per_capita_inr": 140583},
    {"state_name": "Maharashtra", "state_code": "MH", "region": "West", "bank_account_pct": 92.4, "branch_bc_density": 84.2, "digital_payment_pct": 64.8, "credit_deposit_ratio": 96.8, "formal_credit_penetration": 48.2, "wireless_broadband_density": 92.5, "financial_literacy_pct": 39.2, "nsdp_per_capita_inr": 252389},
    {"state_name": "Manipur", "state_code": "MN", "region": "North-East", "bank_account_pct": 74.6, "branch_bc_density": 38.5, "digital_payment_pct": 24.8, "credit_deposit_ratio": 48.2, "formal_credit_penetration": 19.2, "wireless_broadband_density": 54.6, "financial_literacy_pct": 22.8, "nsdp_per_capita_inr": 98500},
    {"state_name": "Meghalaya", "state_code": "ML", "region": "North-East", "bank_account_pct": 75.2, "branch_bc_density": 36.4, "digital_payment_pct": 22.4, "credit_deposit_ratio": 39.5, "formal_credit_penetration": 16.8, "wireless_broadband_density": 53.2, "financial_literacy_pct": 21.5, "nsdp_per_capita_inr": 98838},
    {"state_name": "Mizoram", "state_code": "MZ", "region": "North-East", "bank_account_pct": 85.4, "branch_bc_density": 58.2, "digital_payment_pct": 38.6, "credit_deposit_ratio": 46.8, "formal_credit_penetration": 27.4, "wireless_broadband_density": 68.4, "financial_literacy_pct": 31.2, "nsdp_per_capita_inr": 220000},
    {"state_name": "Nagaland", "state_code": "NL", "region": "North-East", "bank_account_pct": 63.8, "branch_bc_density": 31.2, "digital_payment_pct": 18.6, "credit_deposit_ratio": 34.2, "formal_credit_penetration": 14.5, "wireless_broadband_density": 46.8, "financial_literacy_pct": 17.4, "nsdp_per_capita_inr": 135000},
    {"state_name": "Odisha", "state_code": "OD", "region": "East", "bank_account_pct": 86.2, "branch_bc_density": 48.6, "digital_payment_pct": 34.2, "credit_deposit_ratio": 54.8, "formal_credit_penetration": 29.8, "wireless_broadband_density": 61.4, "financial_literacy_pct": 25.4, "nsdp_per_capita_inr": 150676},
    {"state_name": "Puducherry", "state_code": "PY", "region": "UT", "bank_account_pct": 97.5, "branch_bc_density": 112.4, "digital_payment_pct": 64.2, "credit_deposit_ratio": 74.5, "formal_credit_penetration": 46.8, "wireless_broadband_density": 118.6, "financial_literacy_pct": 41.2, "nsdp_per_capita_inr": 240000},
    {"state_name": "Punjab", "state_code": "PB", "region": "North", "bank_account_pct": 94.2, "branch_bc_density": 108.4, "digital_payment_pct": 58.6, "credit_deposit_ratio": 66.8, "formal_credit_penetration": 50.2, "wireless_broadband_density": 96.4, "financial_literacy_pct": 38.6, "nsdp_per_capita_inr": 181180},
    {"state_name": "Rajasthan", "state_code": "RJ", "region": "North", "bank_account_pct": 86.4, "branch_bc_density": 58.2, "digital_payment_pct": 41.5, "credit_deposit_ratio": 79.4, "formal_credit_penetration": 34.6, "wireless_broadband_density": 72.6, "financial_literacy_pct": 28.4, "nsdp_per_capita_inr": 156149},
    {"state_name": "Sikkim", "state_code": "SK", "region": "North-East", "bank_account_pct": 91.4, "branch_bc_density": 94.2, "digital_payment_pct": 48.6, "credit_deposit_ratio": 49.2, "formal_credit_penetration": 38.4, "wireless_broadband_density": 94.2, "financial_literacy_pct": 36.5, "nsdp_per_capita_inr": 505000},
    {"state_name": "Tamil Nadu", "state_code": "TN", "region": "South", "bank_account_pct": 96.4, "branch_bc_density": 116.8, "digital_payment_pct": 69.4, "credit_deposit_ratio": 108.4, "formal_credit_penetration": 61.2, "wireless_broadband_density": 98.2, "financial_literacy_pct": 42.8, "nsdp_per_capita_inr": 275691},
    {"state_name": "Telangana", "state_code": "TS", "region": "South", "bank_account_pct": 95.1, "branch_bc_density": 94.6, "digital_payment_pct": 71.2, "credit_deposit_ratio": 102.5, "formal_credit_penetration": 57.4, "wireless_broadband_density": 96.8, "financial_literacy_pct": 37.6, "nsdp_per_capita_inr": 312398},
    {"state_name": "Tripura", "state_code": "TR", "region": "North-East", "bank_account_pct": 84.2, "branch_bc_density": 54.6, "digital_payment_pct": 31.2, "credit_deposit_ratio": 49.8, "formal_credit_penetration": 24.6, "wireless_broadband_density": 59.4, "financial_literacy_pct": 25.8, "nsdp_per_capita_inr": 155000},
    {"state_name": "Uttar Pradesh", "state_code": "UP", "region": "North", "bank_account_pct": 81.4, "branch_bc_density": 38.6, "digital_payment_pct": 31.8, "credit_deposit_ratio": 54.2, "formal_credit_penetration": 24.8, "wireless_broadband_density": 56.8, "financial_literacy_pct": 22.4, "nsdp_per_capita_inr": 83636},
    {"state_name": "Uttarakhand", "state_code": "UK", "region": "North", "bank_account_pct": 93.6, "branch_bc_density": 98.4, "digital_payment_pct": 52.6, "credit_deposit_ratio": 56.4, "formal_credit_penetration": 41.2, "wireless_broadband_density": 88.4, "financial_literacy_pct": 37.2, "nsdp_per_capita_inr": 233000},
    {"state_name": "West Bengal", "state_code": "WB", "region": "East", "bank_account_pct": 88.4, "branch_bc_density": 52.8, "digital_payment_pct": 39.6, "credit_deposit_ratio": 64.2, "formal_credit_penetration": 32.4, "wireless_broadband_density": 66.8, "financial_literacy_pct": 28.6, "nsdp_per_capita_inr": 141373}
]

df = pd.DataFrame(raw_data)
df.to_csv(os.path.join(data_dir, "indicators_raw.csv"), index=False)
with open(os.path.join(data_dir, "indicators_raw.json"), "w") as f:
    json.dump(raw_data, f, indent=2)

# Min-Max Normalization function: 0 to 100
def min_max_norm(series):
    return ((series - series.min()) / (series.max() - series.min())) * 100

raw_indicators = [
    "bank_account_pct", "branch_bc_density", "digital_payment_pct",
    "credit_deposit_ratio", "formal_credit_penetration",
    "wireless_broadband_density", "financial_literacy_pct", "nsdp_per_capita_inr"
]

for col in raw_indicators:
    df[col + "_norm"] = min_max_norm(df[col])

# Access Dimension Score (35% RBI Benchmark Weight):
df["access_score"] = 0.50 * df["bank_account_pct_norm"] + 0.50 * df["branch_bc_density_norm"]

# Usage Dimension Score (45% RBI Benchmark Weight):
df["usage_score"] = (
    0.40 * df["digital_payment_pct_norm"] +
    0.30 * df["credit_deposit_ratio_norm"] +
    0.30 * df["formal_credit_penetration_norm"]
)

# Infrastructure & Quality Dimension Score (20% RBI Benchmark Weight):
df["infra_score"] = (
    0.50 * df["wireless_broadband_density_norm"] +
    0.50 * df["financial_literacy_pct_norm"]
)

# Baseline Composite DFI Index (Model A: RBI Baseline Weights 35/45/20)
df["dfi_index"] = 0.35 * df["access_score"] + 0.45 * df["usage_score"] + 0.20 * df["infra_score"]
df["dfi_rank"] = df["dfi_index"].rank(ascending=False, method="min").astype(int)

# Opportunity Gap Metric: Normalized NSDP - DFI Index
df["nsdp_norm"] = df["nsdp_per_capita_inr_norm"]
df["opportunity_gap"] = df["nsdp_norm"] - df["dfi_index"]
df["opportunity_rank"] = df["opportunity_gap"].rank(ascending=False, method="min").astype(int)

# Tier Classification
def assign_tier(score):
    if score >= 75:
        return "Tier 1: Frontrunners"
    elif score >= 50:
        return "Tier 2: Achievers"
    elif score >= 30:
        return "Tier 3: Performers"
    else:
        return "Tier 4: Aspirants"

df["tier"] = df["dfi_index"].apply(assign_tier)

# Quadrant Classification (DFI vs NSDP)
median_dfi = df["dfi_index"].median()
median_nsdp = df["nsdp_per_capita_inr"].median()

def assign_quadrant(row):
    if row["dfi_index"] >= median_dfi and row["nsdp_per_capita_inr"] >= median_nsdp:
        return "Q1: Maturing Leaders (High DFI, High Income)"
    elif row["dfi_index"] >= median_dfi and row["nsdp_per_capita_inr"] < median_nsdp:
        return "Q2: Digital Outperformers (High DFI, Moderate Income)"
    elif row["dfi_index"] < median_dfi and row["nsdp_per_capita_inr"] >= median_nsdp:
        return "Q3: High-Yield Opportunity / Lagging Giants (Low DFI, High Income)"
    else:
        return "Q4: Foundational Frontier (Low DFI, Low Income)"

df["quadrant"] = df.apply(assign_quadrant, axis=1)

# Sensitivity Testing Models:
# Model B: Equal Weights (33.3% Access, 33.3% Usage, 33.3% Infra)
df["model_b_score"] = (1/3) * df["access_score"] + (1/3) * df["usage_score"] + (1/3) * df["infra_score"]
df["model_b_rank"] = df["model_b_score"].rank(ascending=False, method="min").astype(int)

# Model C: Usage-Heavy / Fintech Digital First (20% Access, 60% Usage, 20% Infra)
df["model_c_score"] = 0.20 * df["access_score"] + 0.60 * df["usage_score"] + 0.20 * df["infra_score"]
df["model_c_rank"] = df["model_c_score"].rank(ascending=False, method="min").astype(int)

# Model D: Access & Physical Infra Heavy (50% Access, 30% Usage, 20% Infra)
df["model_d_score"] = 0.50 * df["access_score"] + 0.30 * df["usage_score"] + 0.20 * df["infra_score"]
df["model_d_rank"] = df["model_d_score"].rank(ascending=False, method="min").astype(int)

# Rank Shift vs Model A
df["rank_shift_model_b"] = df["dfi_rank"] - df["model_b_rank"]
df["rank_shift_model_c"] = df["dfi_rank"] - df["model_c_rank"]
df["rank_shift_model_d"] = df["dfi_rank"] - df["model_d_rank"]

# Sort by DFI Rank
df = df.sort_values(by="dfi_rank")

# Save outputs to both scratch directories
for target in [out_dir, artifact_out_dir]:
    df.to_csv(os.path.join(target, "dfi_index_results.csv"), index=False)
    with open(os.path.join(target, "dfi_index_results.json"), "w") as f:
        json.dump(df.to_dict(orient="records"), f, indent=2)

# Sensitivity Spearman Rank Correlation
corr_b, _ = stats.spearmanr(df["dfi_rank"], df["model_b_rank"])
corr_c, _ = stats.spearmanr(df["dfi_rank"], df["model_c_rank"])
corr_d, _ = stats.spearmanr(df["dfi_rank"], df["model_d_rank"])

sensitivity_summary = {
    "spearman_rank_corr_model_a_vs_equal_weights_b": round(float(corr_b), 4),
    "spearman_rank_corr_model_a_vs_usage_heavy_c": round(float(corr_c), 4),
    "spearman_rank_corr_model_a_vs_access_heavy_d": round(float(corr_d), 4),
    "total_states": len(df),
    "top_5_states": df.head(5)[["state_name", "dfi_rank", "dfi_index", "tier"]].to_dict(orient="records"),
    "bottom_5_states": df.tail(5)[["state_name", "dfi_rank", "dfi_index", "tier"]].to_dict(orient="records"),
    "top_5_opportunity_gap_states": df.sort_values(by="opportunity_rank").head(5)[["state_name", "opportunity_rank", "opportunity_gap", "nsdp_per_capita_inr", "dfi_index", "quadrant"]].to_dict(orient="records")
}

for target in [out_dir, artifact_out_dir]:
    with open(os.path.join(target, "sensitivity_summary.json"), "w") as f:
        json.dump(sensitivity_summary, f, indent=2)

print("=== PIPELINE EXECUTION SUCCESSFUL ===")
print("Spearman Rank Correlations:")
print(f"  Model A (RBI Baseline) vs Model B (Equal Weights): {corr_b:.4f}")
print(f"  Model A (RBI Baseline) vs Model C (Usage-Heavy):   {corr_c:.4f}")
print(f"  Model A (RBI Baseline) vs Model D (Access-Heavy):  {corr_d:.4f}")
print("\nTop 5 States:")
for _, row in df.head(5).iterrows():
    print(f"  Rank {row['dfi_rank']:2d}: {row['state_name']:<25} Score: {row['dfi_index']:.2f} ({row['tier']})")
print("\nBottom 5 States:")
for _, row in df.tail(5).iterrows():
    print(f"  Rank {row['dfi_rank']:2d}: {row['state_name']:<25} Score: {row['dfi_index']:.2f} ({row['tier']})")
print("\nTop 5 Opportunity Gap States:")
for _, row in df.sort_values(by="opportunity_rank").head(5).iterrows():
    print(f"  Opp Rank {row['opportunity_rank']:2d}: {row['state_name']:<25} Opp Gap: {row['opportunity_gap']:+.2f} (NSDP: Rs.{row['nsdp_per_capita_inr']:,}, DFI: {row['dfi_index']:.2f})")
