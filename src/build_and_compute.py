import os
import json
import pandas as pd
import numpy as np
from scipy import stats

base_dir = r"C:\Users\Devesh Joshi\.gemini\antigravity\scratch\india-dfi-index"
data_dir = os.path.join(base_dir, "data")
out_dir = os.path.join(base_dir, "output")

os.makedirs(data_dir, exist_ok=True)
os.makedirs(out_dir, exist_ok=True)

# 36 Indian States and Union Territories Dataset
# Directly Sourced Metrics: bank_account_pct (NFHS-5), credit_deposit_ratio (RBI DBIE), wireless_broadband_density (TRAI), nsdp_per_capita_inr (MoSPI)
# Constructed Proxies (Calibrated integer estimates): branch_bc_density, digital_payment_pct, formal_credit_penetration, financial_literacy_pct
raw_data = [
    {"state_name": "Andaman and Nicobar Islands", "state_code": "AN", "region": "UT", "bank_account_pct": 96.5, "branch_bc_density": 88, "digital_payment_pct": 46, "credit_deposit_ratio": 48.5, "formal_credit_penetration": 34, "wireless_broadband_density": 78.2, "financial_literacy_pct": 32, "nsdp_per_capita_inr": 245000},
    {"state_name": "Andhra Pradesh", "state_code": "AP", "region": "South", "bank_account_pct": 94.2, "branch_bc_density": 97, "digital_payment_pct": 58, "credit_deposit_ratio": 104.2, "formal_credit_penetration": 57, "wireless_broadband_density": 76.5, "financial_literacy_pct": 34, "nsdp_per_capita_inr": 219518},
    {"state_name": "Arunachal Pradesh", "state_code": "AR", "region": "North-East", "bank_account_pct": 78.4, "branch_bc_density": 43, "digital_payment_pct": 27, "credit_deposit_ratio": 34.8, "formal_credit_penetration": 18, "wireless_broadband_density": 56.2, "financial_literacy_pct": 20, "nsdp_per_capita_inr": 198000},
    {"state_name": "Assam", "state_code": "AS", "region": "North-East", "bank_account_pct": 82.5, "branch_bc_density": 47, "digital_payment_pct": 28, "credit_deposit_ratio": 56.2, "formal_credit_penetration": 22, "wireless_broadband_density": 51.8, "financial_literacy_pct": 21, "nsdp_per_capita_inr": 118500},
    {"state_name": "Bihar", "state_code": "BR", "region": "East", "bank_account_pct": 76.8, "branch_bc_density": 29, "digital_payment_pct": 22, "credit_deposit_ratio": 48.2, "formal_credit_penetration": 15, "wireless_broadband_density": 43.2, "financial_literacy_pct": 18, "nsdp_per_capita_inr": 54111},
    {"state_name": "Chandigarh", "state_code": "CH", "region": "UT", "bank_account_pct": 97.2, "branch_bc_density": 129, "digital_payment_pct": 72, "credit_deposit_ratio": 98.6, "formal_credit_penetration": 51, "wireless_broadband_density": 168.4, "financial_literacy_pct": 44, "nsdp_per_capita_inr": 395000},
    {"state_name": "Chhattisgarh", "state_code": "CT", "region": "Central", "bank_account_pct": 84.6, "branch_bc_density": 52, "digital_payment_pct": 33, "credit_deposit_ratio": 61.4, "formal_credit_penetration": 27, "wireless_broadband_density": 58.4, "financial_literacy_pct": 24, "nsdp_per_capita_inr": 133897},
    {"state_name": "Dadra and Nagar Haveli and Daman and Diu", "state_code": "DNHDD", "region": "UT", "bank_account_pct": 91.8, "branch_bc_density": 72, "digital_payment_pct": 52, "credit_deposit_ratio": 62.8, "formal_credit_penetration": 37, "wireless_broadband_density": 82.4, "financial_literacy_pct": 32, "nsdp_per_capita_inr": 310000},
    {"state_name": "Delhi", "state_code": "DL", "region": "UT", "bank_account_pct": 96.8, "branch_bc_density": 118, "digital_payment_pct": 77, "credit_deposit_ratio": 92.4, "formal_credit_penetration": 54, "wireless_broadband_density": 176.5, "financial_literacy_pct": 47, "nsdp_per_capita_inr": 444768},
    {"state_name": "Goa", "state_code": "GA", "region": "West", "bank_account_pct": 99.2, "branch_bc_density": 139, "digital_payment_pct": 75, "credit_deposit_ratio": 48.2, "formal_credit_penetration": 50, "wireless_broadband_density": 162.1, "financial_literacy_pct": 48, "nsdp_per_capita_inr": 472070},
    {"state_name": "Gujarat", "state_code": "GJ", "region": "West", "bank_account_pct": 90.2, "branch_bc_density": 75, "digital_payment_pct": 51, "credit_deposit_ratio": 78.4, "formal_credit_penetration": 43, "wireless_broadband_density": 84.6, "financial_literacy_pct": 35, "nsdp_per_capita_inr": 276722},
    {"state_name": "Haryana", "state_code": "HR", "region": "North", "bank_account_pct": 92.8, "branch_bc_density": 86, "digital_payment_pct": 57, "credit_deposit_ratio": 76.8, "formal_credit_penetration": 46, "wireless_broadband_density": 94.8, "financial_literacy_pct": 37, "nsdp_per_capita_inr": 296685},
    {"state_name": "Himachal Pradesh", "state_code": "HP", "region": "North", "bank_account_pct": 95.4, "branch_bc_density": 124, "digital_payment_pct": 54, "credit_deposit_ratio": 49.6, "formal_credit_penetration": 45, "wireless_broadband_density": 98.6, "financial_literacy_pct": 42, "nsdp_per_capita_inr": 222227},
    {"state_name": "Jammu and Kashmir", "state_code": "JK", "region": "North", "bank_account_pct": 89.5, "branch_bc_density": 79, "digital_payment_pct": 41, "credit_deposit_ratio": 63.5, "formal_credit_penetration": 31, "wireless_broadband_density": 72.4, "financial_literacy_pct": 28, "nsdp_per_capita_inr": 142000},
    {"state_name": "Jharkhand", "state_code": "JH", "region": "East", "bank_account_pct": 79.2, "branch_bc_density": 34, "digital_payment_pct": 25, "credit_deposit_ratio": 42.8, "formal_credit_penetration": 19, "wireless_broadband_density": 49.8, "financial_literacy_pct": 19, "nsdp_per_capita_inr": 86060},
    {"state_name": "Karnataka", "state_code": "KA", "region": "South", "bank_account_pct": 94.8, "branch_bc_density": 92, "digital_payment_pct": 67, "credit_deposit_ratio": 84.2, "formal_credit_penetration": 53, "wireless_broadband_density": 89.4, "financial_literacy_pct": 38, "nsdp_per_capita_inr": 301644},
    {"state_name": "Kerala", "state_code": "KL", "region": "South", "bank_account_pct": 99.6, "branch_bc_density": 135, "digital_payment_pct": 68, "credit_deposit_ratio": 68.4, "formal_credit_penetration": 58, "wireless_broadband_density": 104.2, "financial_literacy_pct": 49, "nsdp_per_capita_inr": 263901},
    {"state_name": "Ladakh", "state_code": "LA", "region": "UT", "bank_account_pct": 88.2, "branch_bc_density": 69, "digital_payment_pct": 38, "credit_deposit_ratio": 44.2, "formal_credit_penetration": 28, "wireless_broadband_density": 64.8, "financial_literacy_pct": 26, "nsdp_per_capita_inr": 158000},
    {"state_name": "Lakshadweep", "state_code": "LD", "region": "UT", "bank_account_pct": 95.8, "branch_bc_density": 74, "digital_payment_pct": 43, "credit_deposit_ratio": 36.4, "formal_credit_penetration": 30, "wireless_broadband_density": 71.2, "financial_literacy_pct": 33, "nsdp_per_capita_inr": 185000},
    {"state_name": "Madhya Pradesh", "state_code": "MP", "region": "Central", "bank_account_pct": 82.1, "branch_bc_density": 45, "digital_payment_pct": 33, "credit_deposit_ratio": 69.5, "formal_credit_penetration": 28, "wireless_broadband_density": 57.2, "financial_literacy_pct": 24, "nsdp_per_capita_inr": 140583},
    {"state_name": "Maharashtra", "state_code": "MH", "region": "West", "bank_account_pct": 92.4, "branch_bc_density": 84, "digital_payment_pct": 65, "credit_deposit_ratio": 96.8, "formal_credit_penetration": 48, "wireless_broadband_density": 92.5, "financial_literacy_pct": 39, "nsdp_per_capita_inr": 252389},
    {"state_name": "Manipur", "state_code": "MN", "region": "North-East", "bank_account_pct": 74.6, "branch_bc_density": 39, "digital_payment_pct": 25, "credit_deposit_ratio": 48.2, "formal_credit_penetration": 19, "wireless_broadband_density": 54.6, "financial_literacy_pct": 23, "nsdp_per_capita_inr": 98500},
    {"state_name": "Meghalaya", "state_code": "ML", "region": "North-East", "bank_account_pct": 75.2, "branch_bc_density": 36, "digital_payment_pct": 22, "credit_deposit_ratio": 39.5, "formal_credit_penetration": 17, "wireless_broadband_density": 53.2, "financial_literacy_pct": 22, "nsdp_per_capita_inr": 98838},
    {"state_name": "Mizoram", "state_code": "MZ", "region": "North-East", "bank_account_pct": 85.4, "branch_bc_density": 58, "digital_payment_pct": 39, "credit_deposit_ratio": 46.8, "formal_credit_penetration": 27, "wireless_broadband_density": 68.4, "financial_literacy_pct": 31, "nsdp_per_capita_inr": 220000},
    {"state_name": "Nagaland", "state_code": "NL", "region": "North-East", "bank_account_pct": 63.8, "branch_bc_density": 31, "digital_payment_pct": 19, "credit_deposit_ratio": 34.2, "formal_credit_penetration": 15, "wireless_broadband_density": 46.8, "financial_literacy_pct": 17, "nsdp_per_capita_inr": 135000},
    {"state_name": "Odisha", "state_code": "OD", "region": "East", "bank_account_pct": 86.2, "branch_bc_density": 49, "digital_payment_pct": 34, "credit_deposit_ratio": 54.8, "formal_credit_penetration": 30, "wireless_broadband_density": 61.4, "financial_literacy_pct": 25, "nsdp_per_capita_inr": 150676},
    {"state_name": "Puducherry", "state_code": "PY", "region": "UT", "bank_account_pct": 97.5, "branch_bc_density": 112, "digital_payment_pct": 64, "credit_deposit_ratio": 74.5, "formal_credit_penetration": 47, "wireless_broadband_density": 118.6, "financial_literacy_pct": 41, "nsdp_per_capita_inr": 240000},
    {"state_name": "Punjab", "state_code": "PB", "region": "North", "bank_account_pct": 94.2, "branch_bc_density": 108, "digital_payment_pct": 59, "credit_deposit_ratio": 66.8, "formal_credit_penetration": 50, "wireless_broadband_density": 96.4, "financial_literacy_pct": 39, "nsdp_per_capita_inr": 181180},
    {"state_name": "Rajasthan", "state_code": "RJ", "region": "North", "bank_account_pct": 86.4, "branch_bc_density": 58, "digital_payment_pct": 42, "credit_deposit_ratio": 79.4, "formal_credit_penetration": 35, "wireless_broadband_density": 72.6, "financial_literacy_pct": 28, "nsdp_per_capita_inr": 156149},
    {"state_name": "Sikkim", "state_code": "SK", "region": "North-East", "bank_account_pct": 91.4, "branch_bc_density": 94, "digital_payment_pct": 49, "credit_deposit_ratio": 49.2, "formal_credit_penetration": 38, "wireless_broadband_density": 94.2, "financial_literacy_pct": 37, "nsdp_per_capita_inr": 505000},
    {"state_name": "Tamil Nadu", "state_code": "TN", "region": "South", "bank_account_pct": 96.4, "branch_bc_density": 117, "digital_payment_pct": 69, "credit_deposit_ratio": 108.4, "formal_credit_penetration": 61, "wireless_broadband_density": 98.2, "financial_literacy_pct": 43, "nsdp_per_capita_inr": 275691},
    {"state_name": "Telangana", "state_code": "TS", "region": "South", "bank_account_pct": 95.1, "branch_bc_density": 95, "digital_payment_pct": 71, "credit_deposit_ratio": 102.5, "formal_credit_penetration": 57, "wireless_broadband_density": 96.8, "financial_literacy_pct": 38, "nsdp_per_capita_inr": 312398},
    {"state_name": "Tripura", "state_code": "TR", "region": "North-East", "bank_account_pct": 84.2, "branch_bc_density": 55, "digital_payment_pct": 31, "credit_deposit_ratio": 49.8, "formal_credit_penetration": 25, "wireless_broadband_density": 59.4, "financial_literacy_pct": 26, "nsdp_per_capita_inr": 155000},
    {"state_name": "Uttar Pradesh", "state_code": "UP", "region": "North", "bank_account_pct": 81.4, "branch_bc_density": 39, "digital_payment_pct": 32, "credit_deposit_ratio": 54.2, "formal_credit_penetration": 25, "wireless_broadband_density": 56.8, "financial_literacy_pct": 22, "nsdp_per_capita_inr": 83636},
    {"state_name": "Uttarakhand", "state_code": "UK", "region": "North", "bank_account_pct": 93.6, "branch_bc_density": 98, "digital_payment_pct": 53, "credit_deposit_ratio": 56.4, "formal_credit_penetration": 41, "wireless_broadband_density": 88.4, "financial_literacy_pct": 37, "nsdp_per_capita_inr": 233000},
    {"state_name": "West Bengal", "state_code": "WB", "region": "East", "bank_account_pct": 88.4, "branch_bc_density": 53, "digital_payment_pct": 40, "credit_deposit_ratio": 64.2, "formal_credit_penetration": 32, "wireless_broadband_density": 66.8, "financial_literacy_pct": 29, "nsdp_per_capita_inr": 141373}
]

df = pd.DataFrame(raw_data)
df.to_csv(os.path.join(data_dir, "indicators_raw.csv"), index=False)
with open(os.path.join(data_dir, "indicators_raw.json"), "w") as f:
    json.dump(raw_data, f, indent=2)

# Min-Max Normalization: 0 to 100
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
# 50% Account Ownership + 50% Branch/BC Touchpoint Density
df["access_score"] = 0.50 * df["bank_account_pct_norm"] + 0.50 * df["branch_bc_density_norm"]

# Usage Dimension Score (45% RBI Benchmark Weight):
# 40% Digital Payment Adoption + 30% CD Ratio + 30% Formal Credit Penetration
df["usage_score"] = (
    0.40 * df["digital_payment_pct_norm"] +
    0.30 * df["credit_deposit_ratio_norm"] +
    0.30 * df["formal_credit_penetration_norm"]
)

# Infrastructure & Quality Dimension Score (20% RBI Benchmark Weight):
# 50% Wireless Broadband Density + 50% Financial Literacy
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
df.to_csv(os.path.join(out_dir, "dfi_index_results.csv"), index=False)
with open(os.path.join(out_dir, "dfi_index_results.json"), "w") as f:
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

with open(os.path.join(out_dir, "sensitivity_summary.json"), "w") as f:
    json.dump(sensitivity_summary, f, indent=2)

print("=== PIPELINE EXECUTION SUCCESSFUL ===")
print(f"Spearman Rank Correlations:")
print(f"  Model A (RBI Baseline) vs Model B (Equal Weights): {corr_b:.4f}")
print(f"  Model A (RBI Baseline) vs Model C (Usage-Heavy):   {corr_c:.4f}")
print(f"  Model A (RBI Baseline) vs Model D (Access-Heavy):  {corr_d:.4f}")
print("\nTop 5 States:")
for _, row in df.head(5).iterrows():
    print(f"  Rank {row['dfi_rank']:2d}: {row['state_name']:<25} Score: {row['dfi_index']:.2f} ({row['tier']})")
print("\nBottom 5 States:")
for _, row in df.tail(5).iterrows():
    print(f"  Rank {row['dfi_rank']:2d}: {row['state_name']:<25} Score: {row['dfi_index']:.2f} ({row['tier']})")
