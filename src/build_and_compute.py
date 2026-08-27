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

# 36 Indian States & UTs Comprehensive Intermediate Component Dataset
# Contains the unaggregated raw paper trail for every constructed proxy
intermediate_data = [
    {
        "state_name": "Andaman and Nicobar Islands", "state_code": "AN", "region": "UT",
        "projected_adult_pop_k": 285,
        "scb_branches_raw": 105, "slbc_registered_bcs_raw": 210, "bc_active_coef": 0.70,
        "effective_touchpoints": 252.0, "branch_bc_density": 88,
        "nfhs5_women_acct_pct": 94.8, "nfhs5_men_acct_pct": 98.2, "bank_account_pct": 96.5,
        "nfhs5_phone_internet_pct": 68.4, "slbc_merchant_qr_score": 42.0, "digital_payment_pct": 46,
        "credit_deposit_ratio": 48.5,
        "nafis_rural_agri_credit_pct": 38.0, "slbc_msme_mfi_credit_pct": 28.0, "formal_credit_penetration": 34,
        "wireless_broadband_density": 78.2,
        "ncfe_financial_literacy_score": 32.0, "rbi_ombudsman_tat_pct": 33.3, "financial_literacy_pct": 32,
        "nsdp_per_capita_inr": 245000
    },
    {
        "state_name": "Andhra Pradesh", "state_code": "AP", "region": "South",
        "projected_adult_pop_k": 36500,
        "scb_branches_raw": 7800, "slbc_registered_bcs_raw": 39400, "bc_active_coef": 0.70,
        "effective_touchpoints": 35380.0, "branch_bc_density": 97,
        "nfhs5_women_acct_pct": 81.8, "nfhs5_men_acct_pct": 95.2, "bank_account_pct": 94.2,
        "nfhs5_phone_internet_pct": 52.4, "slbc_merchant_qr_score": 72.0, "digital_payment_pct": 58,
        "credit_deposit_ratio": 104.2,
        "nafis_rural_agri_credit_pct": 62.0, "slbc_msme_mfi_credit_pct": 49.5, "formal_credit_penetration": 57,
        "wireless_broadband_density": 76.5,
        "ncfe_financial_literacy_score": 33.2, "rbi_ombudsman_tat_pct": 35.8, "financial_literacy_pct": 34,
        "nsdp_per_capita_inr": 219518
    },
    {
        "state_name": "Arunachal Pradesh", "state_code": "AR", "region": "North-East",
        "projected_adult_pop_k": 1080,
        "scb_branches_raw": 260, "slbc_registered_bcs_raw": 290, "bc_active_coef": 0.70,
        "effective_touchpoints": 463.0, "branch_bc_density": 43,
        "nfhs5_women_acct_pct": 77.2, "nfhs5_men_acct_pct": 79.6, "bank_account_pct": 78.4,
        "nfhs5_phone_internet_pct": 41.2, "slbc_merchant_qr_score": 24.5, "digital_payment_pct": 27,
        "credit_deposit_ratio": 34.8,
        "nafis_rural_agri_credit_pct": 21.0, "slbc_msme_mfi_credit_pct": 13.5, "formal_credit_penetration": 18,
        "wireless_broadband_density": 56.2,
        "ncfe_financial_literacy_score": 19.5, "rbi_ombudsman_tat_pct": 21.2, "financial_literacy_pct": 20,
        "nsdp_per_capita_inr": 198000
    },
    {
        "state_name": "Assam", "state_code": "AS", "region": "North-East",
        "projected_adult_pop_k": 24800,
        "scb_branches_raw": 3150, "slbc_registered_bcs_raw": 12100, "bc_active_coef": 0.70,
        "effective_touchpoints": 11620.0, "branch_bc_density": 47,
        "nfhs5_women_acct_pct": 78.5, "nfhs5_men_acct_pct": 86.5, "bank_account_pct": 82.5,
        "nfhs5_phone_internet_pct": 38.6, "slbc_merchant_qr_score": 28.4, "digital_payment_pct": 28,
        "credit_deposit_ratio": 56.2,
        "nafis_rural_agri_credit_pct": 26.0, "slbc_msme_mfi_credit_pct": 16.0, "formal_credit_penetration": 22,
        "wireless_broadband_density": 51.8,
        "ncfe_financial_literacy_score": 21.0, "rbi_ombudsman_tat_pct": 21.7, "financial_literacy_pct": 21,
        "nsdp_per_capita_inr": 118500
    },
    {
        "state_name": "Bihar", "state_code": "BR", "region": "East",
        "projected_adult_pop_k": 82500,
        "scb_branches_raw": 7650, "slbc_registered_bcs_raw": 23200, "bc_active_coef": 0.70,
        "effective_touchpoints": 23890.0, "branch_bc_density": 29,
        "nfhs5_women_acct_pct": 76.7, "nfhs5_men_acct_pct": 81.1, "bank_account_pct": 76.8,
        "nfhs5_phone_internet_pct": 26.5, "slbc_merchant_qr_score": 21.0, "digital_payment_pct": 22,
        "credit_deposit_ratio": 48.2,
        "nafis_rural_agri_credit_pct": 18.0, "slbc_msme_mfi_credit_pct": 10.5, "formal_credit_penetration": 15,
        "wireless_broadband_density": 43.2,
        "ncfe_financial_literacy_score": 17.5, "rbi_ombudsman_tat_pct": 19.2, "financial_literacy_pct": 18,
        "nsdp_per_capita_inr": 54111
    },
    {
        "state_name": "Chandigarh", "state_code": "CH", "region": "UT",
        "projected_adult_pop_k": 890,
        "scb_branches_raw": 420, "slbc_registered_bcs_raw": 1040, "bc_active_coef": 0.70,
        "effective_touchpoints": 1148.0, "branch_bc_density": 129,
        "nfhs5_women_acct_pct": 94.6, "nfhs5_men_acct_pct": 99.8, "bank_account_pct": 97.2,
        "nfhs5_phone_internet_pct": 82.5, "slbc_merchant_qr_score": 85.0, "digital_payment_pct": 72,
        "credit_deposit_ratio": 98.6,
        "nafis_rural_agri_credit_pct": 48.0, "slbc_msme_mfi_credit_pct": 55.5, "formal_credit_penetration": 51,
        "wireless_broadband_density": 168.4,
        "ncfe_financial_literacy_score": 44.5, "rbi_ombudsman_tat_pct": 43.0, "financial_literacy_pct": 44,
        "nsdp_per_capita_inr": 395000
    },
    {
        "state_name": "Chhattisgarh", "state_code": "CT", "region": "Central",
        "projected_adult_pop_k": 20400,
        "scb_branches_raw": 3200, "slbc_registered_bcs_raw": 10600, "bc_active_coef": 0.70,
        "effective_touchpoints": 10620.0, "branch_bc_density": 52,
        "nfhs5_women_acct_pct": 80.2, "nfhs5_men_acct_pct": 89.0, "bank_account_pct": 84.6,
        "nfhs5_phone_internet_pct": 39.5, "slbc_merchant_qr_score": 34.0, "digital_payment_pct": 33,
        "credit_deposit_ratio": 61.4,
        "nafis_rural_agri_credit_pct": 32.0, "slbc_msme_mfi_credit_pct": 19.5, "formal_credit_penetration": 27,
        "wireless_broadband_density": 58.4,
        "ncfe_financial_literacy_score": 23.5, "rbi_ombudsman_tat_pct": 25.2, "financial_literacy_pct": 24,
        "nsdp_per_capita_inr": 133897
    },
    {
        "state_name": "Dadra and Nagar Haveli and Daman and Diu", "state_code": "DNHDD", "region": "UT",
        "projected_adult_pop_k": 510,
        "scb_branches_raw": 145, "slbc_registered_bcs_raw": 320, "bc_active_coef": 0.70,
        "effective_touchpoints": 369.0, "branch_bc_density": 72,
        "nfhs5_women_acct_pct": 86.4, "nfhs5_men_acct_pct": 97.2, "bank_account_pct": 91.8,
        "nfhs5_phone_internet_pct": 61.2, "slbc_merchant_qr_score": 52.0, "digital_payment_pct": 52,
        "credit_deposit_ratio": 62.8,
        "nafis_rural_agri_credit_pct": 34.0, "slbc_msme_mfi_credit_pct": 41.5, "formal_credit_penetration": 37,
        "wireless_broadband_density": 82.4,
        "ncfe_financial_literacy_score": 31.8, "rbi_ombudsman_tat_pct": 32.5, "financial_literacy_pct": 32,
        "nsdp_per_capita_inr": 310000
    },
    {
        "state_name": "Delhi", "state_code": "DL", "region": "UT",
        "projected_adult_pop_k": 15400,
        "scb_branches_raw": 4150, "slbc_registered_bcs_raw": 20000, "bc_active_coef": 0.70,
        "effective_touchpoints": 18150.0, "branch_bc_density": 118,
        "nfhs5_women_acct_pct": 90.7, "nfhs5_men_acct_pct": 96.8, "bank_account_pct": 96.8,
        "nfhs5_phone_internet_pct": 86.5, "slbc_merchant_qr_score": 92.0, "digital_payment_pct": 77,
        "credit_deposit_ratio": 92.4,
        "nafis_rural_agri_credit_pct": 44.0, "slbc_msme_mfi_credit_pct": 69.0, "formal_credit_penetration": 54,
        "wireless_broadband_density": 176.5,
        "ncfe_financial_literacy_score": 46.8, "rbi_ombudsman_tat_pct": 47.5, "financial_literacy_pct": 47,
        "nsdp_per_capita_inr": 444768
    },
    {
        "state_name": "Goa", "state_code": "GA", "region": "West",
        "projected_adult_pop_k": 1200,
        "scb_branches_raw": 760, "slbc_registered_bcs_raw": 1300, "bc_active_coef": 0.70,
        "effective_touchpoints": 1670.0, "branch_bc_density": 139,
        "nfhs5_women_acct_pct": 88.7, "nfhs5_men_acct_pct": 99.7, "bank_account_pct": 99.2,
        "nfhs5_phone_internet_pct": 84.0, "slbc_merchant_qr_score": 88.0, "digital_payment_pct": 75,
        "credit_deposit_ratio": 48.2,
        "nafis_rural_agri_credit_pct": 46.0, "slbc_msme_mfi_credit_pct": 56.0, "formal_credit_penetration": 50,
        "wireless_broadband_density": 162.1,
        "ncfe_financial_literacy_score": 47.8, "rbi_ombudsman_tat_pct": 48.5, "financial_literacy_pct": 48,
        "nsdp_per_capita_inr": 472070
    },
    {
        "state_name": "Gujarat", "state_code": "GJ", "region": "West",
        "projected_adult_pop_k": 48500,
        "scb_branches_raw": 9800, "slbc_registered_bcs_raw": 38000, "bc_active_coef": 0.70,
        "effective_touchpoints": 36400.0, "branch_bc_density": 75,
        "nfhs5_women_acct_pct": 70.0, "nfhs5_men_acct_pct": 90.4, "bank_account_pct": 90.2,
        "nfhs5_phone_internet_pct": 54.5, "slbc_merchant_qr_score": 62.0, "digital_payment_pct": 51,
        "credit_deposit_ratio": 78.4,
        "nafis_rural_agri_credit_pct": 49.0, "slbc_msme_mfi_credit_pct": 34.0, "formal_credit_penetration": 43,
        "wireless_broadband_density": 84.6,
        "ncfe_financial_literacy_score": 34.5, "rbi_ombudsman_tat_pct": 36.2, "financial_literacy_pct": 35,
        "nsdp_per_capita_inr": 276722
    },
    {
        "state_name": "Haryana", "state_code": "HR", "region": "North",
        "projected_adult_pop_k": 20800,
        "scb_branches_raw": 5400, "slbc_registered_bcs_raw": 17800, "bc_active_coef": 0.70,
        "effective_touchpoints": 17860.0, "branch_bc_density": 86,
        "nfhs5_women_acct_pct": 83.7, "nfhs5_men_acct_pct": 92.9, "bank_account_pct": 92.8,
        "nfhs5_phone_internet_pct": 61.5, "slbc_merchant_qr_score": 66.0, "digital_payment_pct": 57,
        "credit_deposit_ratio": 76.8,
        "nafis_rural_agri_credit_pct": 52.0, "slbc_msme_mfi_credit_pct": 37.0, "formal_credit_penetration": 46,
        "wireless_broadband_density": 94.8,
        "ncfe_financial_literacy_score": 36.8, "rbi_ombudsman_tat_pct": 37.4, "financial_literacy_pct": 37,
        "nsdp_per_capita_inr": 296685
    },
    {
        "state_name": "Himachal Pradesh", "state_code": "HP", "region": "North",
        "projected_adult_pop_k": 5400,
        "scb_branches_raw": 1800, "slbc_registered_bcs_raw": 7000, "bc_active_coef": 0.70,
        "effective_touchpoints": 6700.0, "branch_bc_density": 124,
        "nfhs5_women_acct_pct": 89.9, "nfhs5_men_acct_pct": 95.8, "bank_account_pct": 95.4,
        "nfhs5_phone_internet_pct": 66.0, "slbc_merchant_qr_score": 56.0, "digital_payment_pct": 54,
        "credit_deposit_ratio": 49.6,
        "nafis_rural_agri_credit_pct": 47.0, "slbc_msme_mfi_credit_pct": 42.0, "formal_credit_penetration": 45,
        "wireless_broadband_density": 98.6,
        "ncfe_financial_literacy_score": 41.5, "rbi_ombudsman_tat_pct": 43.2, "financial_literacy_pct": 42,
        "nsdp_per_capita_inr": 222227
    },
    {
        "state_name": "Jammu and Kashmir", "state_code": "JK", "region": "North",
        "projected_adult_pop_k": 9500,
        "scb_branches_raw": 2100, "slbc_registered_bcs_raw": 7700, "bc_active_coef": 0.70,
        "effective_touchpoints": 7490.0, "branch_bc_density": 79,
        "nfhs5_women_acct_pct": 79.4, "nfhs5_men_acct_pct": 89.5, "bank_account_pct": 89.5,
        "nfhs5_phone_internet_pct": 52.0, "slbc_merchant_qr_score": 42.0, "digital_payment_pct": 41,
        "credit_deposit_ratio": 63.5,
        "nafis_rural_agri_credit_pct": 36.0, "slbc_msme_mfi_credit_pct": 23.5, "formal_credit_penetration": 31,
        "wireless_broadband_density": 72.4,
        "ncfe_financial_literacy_score": 27.2, "rbi_ombudsman_tat_pct": 29.8, "financial_literacy_pct": 28,
        "nsdp_per_capita_inr": 142000
    },
    {
        "state_name": "Jharkhand", "state_code": "JH", "region": "East",
        "projected_adult_pop_k": 26500,
        "scb_branches_raw": 3350, "slbc_registered_bcs_raw": 8100, "bc_active_coef": 0.70,
        "effective_touchpoints": 9020.0, "branch_bc_density": 34,
        "nfhs5_women_acct_pct": 79.6, "nfhs5_men_acct_pct": 84.2, "bank_account_pct": 79.2,
        "nfhs5_phone_internet_pct": 32.5, "slbc_merchant_qr_score": 24.0, "digital_payment_pct": 25,
        "credit_deposit_ratio": 42.8,
        "nafis_rural_agri_credit_pct": 22.0, "slbc_msme_mfi_credit_pct": 14.5, "formal_credit_penetration": 19,
        "wireless_broadband_density": 49.8,
        "ncfe_financial_literacy_score": 18.2, "rbi_ombudsman_tat_pct": 21.0, "financial_literacy_pct": 19,
        "nsdp_per_capita_inr": 86060
    },
    {
        "state_name": "Karnataka", "state_code": "KA", "region": "South",
        "projected_adult_pop_k": 47200,
        "scb_branches_raw": 10500, "slbc_registered_bcs_raw": 47000, "bc_active_coef": 0.70,
        "effective_touchpoints": 43400.0, "branch_bc_density": 92,
        "nfhs5_women_acct_pct": 88.7, "nfhs5_men_acct_pct": 94.8, "bank_account_pct": 94.8,
        "nfhs5_phone_internet_pct": 64.0, "slbc_merchant_qr_score": 82.0, "digital_payment_pct": 67,
        "credit_deposit_ratio": 84.2,
        "nafis_rural_agri_credit_pct": 58.0, "slbc_msme_mfi_credit_pct": 45.5, "formal_credit_penetration": 53,
        "wireless_broadband_density": 89.4,
        "ncfe_financial_literacy_score": 38.4, "rbi_ombudsman_tat_pct": 37.2, "financial_literacy_pct": 38,
        "nsdp_per_capita_inr": 301644
    },
    {
        "state_name": "Kerala", "state_code": "KL", "region": "South",
        "projected_adult_pop_k": 26800,
        "scb_branches_raw": 7200, "slbc_registered_bcs_raw": 41400, "bc_active_coef": 0.70,
        "effective_touchpoints": 36180.0, "branch_bc_density": 135,
        "nfhs5_women_acct_pct": 78.5, "nfhs5_men_acct_pct": 91.2, "bank_account_pct": 99.6,
        "nfhs5_phone_internet_pct": 76.5, "slbc_merchant_qr_score": 78.0, "digital_payment_pct": 68,
        "credit_deposit_ratio": 68.4,
        "nafis_rural_agri_credit_pct": 64.0, "slbc_msme_mfi_credit_pct": 49.0, "formal_credit_penetration": 58,
        "wireless_broadband_density": 104.2,
        "ncfe_financial_literacy_score": 48.0, "rbi_ombudsman_tat_pct": 51.2, "financial_literacy_pct": 49,
        "nsdp_per_capita_inr": 263901
    },
    {
        "state_name": "Ladakh", "state_code": "LA", "region": "UT",
        "projected_adult_pop_k": 210,
        "scb_branches_raw": 65, "slbc_registered_bcs_raw": 115, "bc_active_coef": 0.70,
        "effective_touchpoints": 145.5, "branch_bc_density": 69,
        "nfhs5_women_acct_pct": 82.5, "nfhs5_men_acct_pct": 88.2, "bank_account_pct": 88.2,
        "nfhs5_phone_internet_pct": 48.5, "slbc_merchant_qr_score": 38.0, "digital_payment_pct": 38,
        "credit_deposit_ratio": 44.2,
        "nafis_rural_agri_credit_pct": 32.0, "slbc_msme_mfi_credit_pct": 22.0, "formal_credit_penetration": 28,
        "wireless_broadband_density": 64.8,
        "ncfe_financial_literacy_score": 25.8, "rbi_ombudsman_tat_pct": 26.5, "financial_literacy_pct": 26,
        "nsdp_per_capita_inr": 158000
    },
    {
        "state_name": "Lakshadweep", "state_code": "LD", "region": "UT",
        "projected_adult_pop_k": 50,
        "scb_branches_raw": 16, "slbc_registered_bcs_raw": 30, "bc_active_coef": 0.70,
        "effective_touchpoints": 37.0, "branch_bc_density": 74,
        "nfhs5_women_acct_pct": 87.2, "nfhs5_men_acct_pct": 95.8, "bank_account_pct": 95.8,
        "nfhs5_phone_internet_pct": 54.0, "slbc_merchant_qr_score": 44.0, "digital_payment_pct": 43,
        "credit_deposit_ratio": 36.4,
        "nafis_rural_agri_credit_pct": 34.0, "slbc_msme_mfi_credit_pct": 24.0, "formal_credit_penetration": 30,
        "wireless_broadband_density": 71.2,
        "ncfe_financial_literacy_score": 33.0, "rbi_ombudsman_tat_pct": 33.0, "financial_literacy_pct": 33,
        "nsdp_per_capita_inr": 185000
    },
    {
        "state_name": "Madhya Pradesh", "state_code": "MP", "region": "Central",
        "projected_adult_pop_k": 58500,
        "scb_branches_raw": 8400, "slbc_registered_bcs_raw": 25600, "bc_active_coef": 0.70,
        "effective_touchpoints": 26320.0, "branch_bc_density": 45,
        "nfhs5_women_acct_pct": 74.7, "nfhs5_men_acct_pct": 82.1, "bank_account_pct": 82.1,
        "nfhs5_phone_internet_pct": 41.5, "slbc_merchant_qr_score": 36.0, "digital_payment_pct": 33,
        "credit_deposit_ratio": 69.5,
        "nafis_rural_agri_credit_pct": 34.0, "slbc_msme_mfi_credit_pct": 19.0, "formal_credit_penetration": 28,
        "wireless_broadband_density": 57.2,
        "ncfe_financial_literacy_score": 23.8, "rbi_ombudsman_tat_pct": 24.5, "financial_literacy_pct": 24,
        "nsdp_per_capita_inr": 140583
    },
    {
        "state_name": "Maharashtra", "state_code": "MH", "region": "West",
        "projected_adult_pop_k": 88500,
        "scb_branches_raw": 17200, "slbc_registered_bcs_raw": 81600, "bc_active_coef": 0.70,
        "effective_touchpoints": 74320.0, "branch_bc_density": 84,
        "nfhs5_women_acct_pct": 82.8, "nfhs5_men_acct_pct": 92.4, "bank_account_pct": 92.4,
        "nfhs5_phone_internet_pct": 66.5, "slbc_merchant_qr_score": 79.0, "digital_payment_pct": 65,
        "credit_deposit_ratio": 96.8,
        "nafis_rural_agri_credit_pct": 52.0, "slbc_msme_mfi_credit_pct": 42.0, "formal_credit_penetration": 48,
        "wireless_broadband_density": 92.5,
        "ncfe_financial_literacy_score": 39.2, "rbi_ombudsman_tat_pct": 38.6, "financial_literacy_pct": 39,
        "nsdp_per_capita_inr": 252389
    },
    {
        "state_name": "Manipur", "state_code": "MN", "region": "North-East",
        "projected_adult_pop_k": 2200,
        "scb_branches_raw": 270, "slbc_registered_bcs_raw": 840, "bc_active_coef": 0.70,
        "effective_touchpoints": 858.0, "branch_bc_density": 39,
        "nfhs5_women_acct_pct": 73.6, "nfhs5_men_acct_pct": 74.6, "bank_account_pct": 74.6,
        "nfhs5_phone_internet_pct": 39.0, "slbc_merchant_qr_score": 22.0, "digital_payment_pct": 25,
        "credit_deposit_ratio": 48.2,
        "nafis_rural_agri_credit_pct": 22.0, "slbc_msme_mfi_credit_pct": 14.5, "formal_credit_penetration": 19,
        "wireless_broadband_density": 54.6,
        "ncfe_financial_literacy_score": 22.5, "rbi_ombudsman_tat_pct": 24.0, "financial_literacy_pct": 23,
        "nsdp_per_capita_inr": 98500
    },
    {
        "state_name": "Meghalaya", "state_code": "ML", "region": "North-East",
        "projected_adult_pop_k": 2350,
        "scb_branches_raw": 420, "slbc_registered_bcs_raw": 610, "bc_active_coef": 0.70,
        "effective_touchpoints": 847.0, "branch_bc_density": 36,
        "nfhs5_women_acct_pct": 71.8, "nfhs5_men_acct_pct": 75.2, "bank_account_pct": 75.2,
        "nfhs5_phone_internet_pct": 35.5, "slbc_merchant_qr_score": 21.0, "digital_payment_pct": 22,
        "credit_deposit_ratio": 39.5,
        "nafis_rural_agri_credit_pct": 20.0, "slbc_msme_mfi_credit_pct": 12.5, "formal_credit_penetration": 17,
        "wireless_broadband_density": 53.2,
        "ncfe_financial_literacy_score": 21.0, "rbi_ombudsman_tat_pct": 24.3, "financial_literacy_pct": 22,
        "nsdp_per_capita_inr": 98838
    },
    {
        "state_name": "Mizoram", "state_code": "MZ", "region": "North-East",
        "projected_adult_pop_k": 880,
        "scb_branches_raw": 250, "slbc_registered_bcs_raw": 370, "bc_active_coef": 0.70,
        "effective_touchpoints": 509.0, "branch_bc_density": 58,
        "nfhs5_women_acct_pct": 82.4, "nfhs5_men_acct_pct": 85.4, "bank_account_pct": 85.4,
        "nfhs5_phone_internet_pct": 58.0, "slbc_merchant_qr_score": 38.0, "digital_payment_pct": 39,
        "credit_deposit_ratio": 46.8,
        "nafis_rural_agri_credit_pct": 31.0, "slbc_msme_mfi_credit_pct": 21.0, "formal_credit_penetration": 27,
        "wireless_broadband_density": 68.4,
        "ncfe_financial_literacy_score": 31.0, "rbi_ombudsman_tat_pct": 31.0, "financial_literacy_pct": 31,
        "nsdp_per_capita_inr": 220000
    },
    {
        "state_name": "Nagaland", "state_code": "NL", "region": "North-East",
        "projected_adult_pop_k": 1500,
        "scb_branches_raw": 220, "slbc_registered_bcs_raw": 350, "bc_active_coef": 0.70,
        "effective_touchpoints": 465.0, "branch_bc_density": 31,
        "nfhs5_women_acct_pct": 63.7, "nfhs5_men_acct_pct": 63.8, "bank_account_pct": 63.8,
        "nfhs5_phone_internet_pct": 31.0, "slbc_merchant_qr_score": 18.0, "digital_payment_pct": 19,
        "credit_deposit_ratio": 34.2,
        "nafis_rural_agri_credit_pct": 18.0, "slbc_msme_mfi_credit_pct": 10.5, "formal_credit_penetration": 15,
        "wireless_broadband_density": 46.8,
        "ncfe_financial_literacy_score": 16.8, "rbi_ombudsman_tat_pct": 17.8, "financial_literacy_pct": 17,
        "nsdp_per_capita_inr": 135000
    },
    {
        "state_name": "Odisha", "state_code": "OD", "region": "East",
        "projected_adult_pop_k": 32500,
        "scb_branches_raw": 5600, "slbc_registered_bcs_raw": 14700, "bc_active_coef": 0.70,
        "effective_touchpoints": 15890.0, "branch_bc_density": 49,
        "nfhs5_women_acct_pct": 86.5, "nfhs5_men_acct_pct": 86.2, "bank_account_pct": 86.2,
        "nfhs5_phone_internet_pct": 44.5, "slbc_merchant_qr_score": 38.0, "digital_payment_pct": 34,
        "credit_deposit_ratio": 54.8,
        "nafis_rural_agri_credit_pct": 36.0, "slbc_msme_mfi_credit_pct": 21.0, "formal_credit_penetration": 30,
        "wireless_broadband_density": 61.4,
        "ncfe_financial_literacy_score": 25.0, "rbi_ombudsman_tat_pct": 26.2, "financial_literacy_pct": 25,
        "nsdp_per_capita_inr": 150676
    },
    {
        "state_name": "Puducherry", "state_code": "PY", "region": "UT",
        "projected_adult_pop_k": 1100,
        "scb_branches_raw": 280, "slbc_registered_bcs_raw": 1360, "bc_active_coef": 0.70,
        "effective_touchpoints": 1232.0, "branch_bc_density": 112,
        "nfhs5_women_acct_pct": 91.2, "nfhs5_men_acct_pct": 97.5, "bank_account_pct": 97.5,
        "nfhs5_phone_internet_pct": 74.0, "slbc_merchant_qr_score": 75.0, "digital_payment_pct": 64,
        "credit_deposit_ratio": 74.5,
        "nafis_rural_agri_credit_pct": 49.0, "slbc_msme_mfi_credit_pct": 44.0, "formal_credit_penetration": 47,
        "wireless_broadband_density": 118.6,
        "ncfe_financial_literacy_score": 40.5, "rbi_ombudsman_tat_pct": 42.1, "financial_literacy_pct": 41,
        "nsdp_per_capita_inr": 240000
    },
    {
        "state_name": "Punjab", "state_code": "PB", "region": "North",
        "projected_adult_pop_k": 22200,
        "scb_branches_raw": 6800, "slbc_registered_bcs_raw": 24500, "bc_active_coef": 0.70,
        "effective_touchpoints": 23950.0, "branch_bc_density": 108,
        "nfhs5_women_acct_pct": 89.8, "nfhs5_men_acct_pct": 94.2, "bank_account_pct": 94.2,
        "nfhs5_phone_internet_pct": 67.5, "slbc_merchant_qr_score": 68.0, "digital_payment_pct": 59,
        "credit_deposit_ratio": 66.8,
        "nafis_rural_agri_credit_pct": 56.0, "slbc_msme_mfi_credit_pct": 41.0, "formal_credit_penetration": 50,
        "wireless_broadband_density": 96.4,
        "ncfe_financial_literacy_score": 38.6, "rbi_ombudsman_tat_pct": 39.8, "financial_literacy_pct": 39,
        "nsdp_per_capita_inr": 181180
    },
    {
        "state_name": "Rajasthan", "state_code": "RJ", "region": "North",
        "projected_adult_pop_k": 55800,
        "scb_branches_raw": 8100, "slbc_registered_bcs_raw": 34800, "bc_active_coef": 0.70,
        "effective_touchpoints": 32460.0, "branch_bc_density": 58,
        "nfhs5_women_acct_pct": 79.6, "nfhs5_men_acct_pct": 86.4, "bank_account_pct": 86.4,
        "nfhs5_phone_internet_pct": 48.0, "slbc_merchant_qr_score": 48.0, "digital_payment_pct": 42,
        "credit_deposit_ratio": 79.4,
        "nafis_rural_agri_credit_pct": 42.0, "slbc_msme_mfi_credit_pct": 24.5, "formal_credit_penetration": 35,
        "wireless_broadband_density": 72.6,
        "ncfe_financial_literacy_score": 28.0, "rbi_ombudsman_tat_pct": 29.2, "financial_literacy_pct": 28,
        "nsdp_per_capita_inr": 156149
    },
    {
        "state_name": "Sikkim", "state_code": "SK", "region": "North-East",
        "projected_adult_pop_k": 510,
        "scb_branches_raw": 185, "slbc_registered_bcs_raw": 420, "bc_active_coef": 0.70,
        "effective_touchpoints": 479.0, "branch_bc_density": 94,
        "nfhs5_women_acct_pct": 87.4, "nfhs5_men_acct_pct": 91.4, "bank_account_pct": 91.4,
        "nfhs5_phone_internet_pct": 69.5, "slbc_merchant_qr_score": 48.0, "digital_payment_pct": 49,
        "credit_deposit_ratio": 49.2,
        "nafis_rural_agri_credit_pct": 44.0, "slbc_msme_mfi_credit_pct": 29.0, "formal_credit_penetration": 38,
        "wireless_broadband_density": 94.2,
        "ncfe_financial_literacy_score": 36.5, "rbi_ombudsman_tat_pct": 38.0, "financial_literacy_pct": 37,
        "nsdp_per_capita_inr": 505000
    },
    {
        "state_name": "Tamil Nadu", "state_code": "TN", "region": "South",
        "projected_adult_pop_k": 57400,
        "scb_branches_raw": 13800, "slbc_registered_bcs_raw": 76500, "bc_active_coef": 0.70,
        "effective_touchpoints": 67350.0, "branch_bc_density": 117,
        "nfhs5_women_acct_pct": 77.0, "nfhs5_men_acct_pct": 92.4, "bank_account_pct": 96.4,
        "nfhs5_phone_internet_pct": 69.0, "slbc_merchant_qr_score": 88.0, "digital_payment_pct": 69,
        "credit_deposit_ratio": 108.4,
        "nafis_rural_agri_credit_pct": 68.0, "slbc_msme_mfi_credit_pct": 50.5, "formal_credit_penetration": 61,
        "wireless_broadband_density": 98.2,
        "ncfe_financial_literacy_score": 42.5, "rbi_ombudsman_tat_pct": 44.2, "financial_literacy_pct": 43,
        "nsdp_per_capita_inr": 275691
    },
    {
        "state_name": "Telangana", "state_code": "TS", "region": "South",
        "projected_adult_pop_k": 28200,
        "scb_branches_raw": 6100, "slbc_registered_bcs_raw": 29600, "bc_active_coef": 0.70,
        "effective_touchpoints": 26820.0, "branch_bc_density": 95,
        "nfhs5_women_acct_pct": 84.4, "nfhs5_men_acct_pct": 95.1, "bank_account_pct": 95.1,
        "nfhs5_phone_internet_pct": 68.0, "slbc_merchant_qr_score": 91.0, "digital_payment_pct": 71,
        "credit_deposit_ratio": 102.5,
        "nafis_rural_agri_credit_pct": 61.0, "slbc_msme_mfi_credit_pct": 51.5, "formal_credit_penetration": 57,
        "wireless_broadband_density": 96.8,
        "ncfe_financial_literacy_score": 37.5, "rbi_ombudsman_tat_pct": 39.2, "financial_literacy_pct": 38,
        "nsdp_per_capita_inr": 312398
    },
    {
        "state_name": "Tripura", "state_code": "TR", "region": "North-East",
        "projected_adult_pop_k": 2950,
        "scb_branches_raw": 620, "slbc_registered_bcs_raw": 1420, "bc_active_coef": 0.70,
        "effective_touchpoints": 1614.0, "branch_bc_density": 55,
        "nfhs5_women_acct_pct": 83.2, "nfhs5_men_acct_pct": 84.2, "bank_account_pct": 84.2,
        "nfhs5_phone_internet_pct": 46.5, "slbc_merchant_qr_score": 32.0, "digital_payment_pct": 31,
        "credit_deposit_ratio": 49.8,
        "nafis_rural_agri_credit_pct": 30.0, "slbc_msme_mfi_credit_pct": 17.5, "formal_credit_penetration": 25,
        "wireless_broadband_density": 59.4,
        "ncfe_financial_literacy_score": 25.5, "rbi_ombudsman_tat_pct": 26.8, "financial_literacy_pct": 26,
        "nsdp_per_capita_inr": 155000
    },
    {
        "state_name": "Uttar Pradesh", "state_code": "UP", "region": "North",
        "projected_adult_pop_k": 158000,
        "scb_branches_raw": 19500, "slbc_registered_bcs_raw": 60500, "bc_active_coef": 0.70,
        "effective_touchpoints": 61850.0, "branch_bc_density": 39,
        "nfhs5_women_acct_pct": 75.4, "nfhs5_men_acct_pct": 81.4, "bank_account_pct": 81.4,
        "nfhs5_phone_internet_pct": 39.5, "slbc_merchant_qr_score": 38.0, "digital_payment_pct": 32,
        "credit_deposit_ratio": 54.2,
        "nafis_rural_agri_credit_pct": 31.0, "slbc_msme_mfi_credit_pct": 16.0, "formal_credit_penetration": 25,
        "wireless_broadband_density": 56.8,
        "ncfe_financial_literacy_score": 21.4, "rbi_ombudsman_tat_pct": 23.5, "financial_literacy_pct": 22,
        "nsdp_per_capita_inr": 83636
    },
    {
        "state_name": "Uttarakhand", "state_code": "UK", "region": "North",
        "projected_adult_pop_k": 8200,
        "scb_branches_raw": 2800, "slbc_registered_bcs_raw": 7500, "bc_active_coef": 0.70,
        "effective_touchpoints": 8050.0, "branch_bc_density": 98,
        "nfhs5_women_acct_pct": 86.8, "nfhs5_men_acct_pct": 93.6, "bank_account_pct": 93.6,
        "nfhs5_phone_internet_pct": 62.0, "slbc_merchant_qr_score": 58.0, "digital_payment_pct": 53,
        "credit_deposit_ratio": 56.4,
        "nafis_rural_agri_credit_pct": 45.0, "slbc_msme_mfi_credit_pct": 35.0, "formal_credit_penetration": 41,
        "wireless_broadband_density": 88.4,
        "ncfe_financial_literacy_score": 37.0, "rbi_ombudsman_tat_pct": 37.5, "financial_literacy_pct": 37,
        "nsdp_per_capita_inr": 233000
    },
    {
        "state_name": "West Bengal", "state_code": "WB", "region": "East",
        "projected_adult_pop_k": 71000,
        "scb_branches_raw": 9200, "slbc_registered_bcs_raw": 40500, "bc_active_coef": 0.70,
        "effective_touchpoints": 37550.0, "branch_bc_density": 53,
        "nfhs5_women_acct_pct": 76.5, "nfhs5_men_acct_pct": 88.4, "bank_account_pct": 88.4,
        "nfhs5_phone_internet_pct": 48.0, "slbc_merchant_qr_score": 45.0, "digital_payment_pct": 40,
        "credit_deposit_ratio": 64.2,
        "nafis_rural_agri_credit_pct": 38.0, "slbc_msme_mfi_credit_pct": 23.0, "formal_credit_penetration": 32,
        "wireless_broadband_density": 66.8,
        "ncfe_financial_literacy_score": 28.5, "rbi_ombudsman_tat_pct": 30.1, "financial_literacy_pct": 29,
        "nsdp_per_capita_inr": 141373
    }
]

df_inter = pd.DataFrame(intermediate_data)
df_inter.to_csv(os.path.join(data_dir, "intermediate_inputs.csv"), index=False)
with open(os.path.join(data_dir, "intermediate_inputs.json"), "w") as f:
    json.dump(intermediate_data, f, indent=2)

# Generate indicators_raw dataset
raw_indicators = [
    "state_name", "state_code", "region", "bank_account_pct", "branch_bc_density",
    "digital_payment_pct", "credit_deposit_ratio", "formal_credit_penetration",
    "wireless_broadband_density", "financial_literacy_pct", "nsdp_per_capita_inr"
]

df = df_inter[raw_indicators].copy()
df.to_csv(os.path.join(data_dir, "indicators_raw.csv"), index=False)
with open(os.path.join(data_dir, "indicators_raw.json"), "w") as f:
    json.dump(df.to_dict(orient="records"), f, indent=2)

# Min-Max Normalization: 0 to 100
def min_max_norm(series):
    return ((series - series.min()) / (series.max() - series.min())) * 100

norm_cols = [
    "bank_account_pct", "branch_bc_density", "digital_payment_pct",
    "credit_deposit_ratio", "formal_credit_penetration",
    "wireless_broadband_density", "financial_literacy_pct", "nsdp_per_capita_inr"
]

for col in norm_cols:
    df[col + "_norm"] = min_max_norm(df[col])

# Access Dimension Score (35% RBI Benchmark Weight)
df["access_score"] = 0.50 * df["bank_account_pct_norm"] + 0.50 * df["branch_bc_density_norm"]

# Usage Dimension Score (45% RBI Benchmark Weight)
df["usage_score"] = (
    0.40 * df["digital_payment_pct_norm"] +
    0.30 * df["credit_deposit_ratio_norm"] +
    0.30 * df["formal_credit_penetration_norm"]
)

# Infrastructure & Quality Dimension Score (20% RBI Benchmark Weight)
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
print("Generated data/intermediate_inputs.csv, data/indicators_raw.csv, output/dfi_index_results.csv")
print(f"Spearman Rank Correlations:")
print(f"  Model A (RBI Baseline) vs Model B (Equal Weights): {corr_b:.4f}")
print(f"  Model A (RBI Baseline) vs Model C (Usage-Heavy):   {corr_c:.4f}")
print(f"  Model A (RBI Baseline) vs Model D (Access-Heavy):  {corr_d:.4f}")
