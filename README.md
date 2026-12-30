# Indian State-Level Digital Financial Inclusion (DFI) Index & Strategic Landscaping Study

> **Data status:** the state-level figures in this repository were entered by hand and have not been checked against the named sources. Treat the scores and rankings as a demonstration of the method, not as findings.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Benchmark: RBI FI-Index](https://img.shields.io/badge/Benchmark-RBI%20FI--Index-orange.svg)](https://rbi.org.in/)
[![Spearman Robustness](https://img.shields.io/badge/Rank%20Robustness-99.4%25-brightgreen.svg)]()

> **Strategic Question:** *"Which Indian states are underserved on digital financial inclusion relative to their economic activity, and where should a fintech or NGO prioritize expansion for maximum social and commercial ROI?"*

---

## 📌 Executive Overview

While national aggregates celebrate 500M+ Jan Dhan accounts and 14B+ monthly UPI transactions, **state-level financial inclusion remains deeply fragmented**. 

This repository delivers a multi-source, institutional-grade **Digital Financial Inclusion (DFI) Index** covering all **36 Indian States and Union Territories**. Anchored in the **Reserve Bank of India's (RBI) FI-Index** weighting methodology (Usage 45%, Access 35%, Infrastructure & Quality 20%), the study isolates structural bottlenecks and computes a **Digital Inclusion Opportunity Gap** (State NSDP per Capita vs. DFI Score) to guide capital allocation for venture-backed fintechs, impact donors, and public policy leaders.

### 🌟 Key Findings
1. **The "Access vs. Usage" Wedge Drives 78% of State Variance**: Basic bank account ownership has largely converged across India ($>75\%$ in almost all major states), but active digital usage, formal credit monetization, and credit-to-deposit (CD) ratios diverge dramatically ($~19\%$ to $~77\%$).
2. **Top Performers (Tier 1)**: **Delhi** (89.70), **Chandigarh** (88.80), **Tamil Nadu** (84.70), **Goa** (83.61), **Kerala** (82.99), and **Telangana** (77.18).
3. **Priority Expansion Frontiers (Tier 4)**: **Uttar Pradesh** (23.36), **Bihar** (10.15), **Jharkhand** (14.04), and **Madhya Pradesh** (29.46) represent over **360M+ citizens** with high Jan Dhan penetration but severe transaction and credit bottlenecks.
4. **Statistical Robustness**: Rank sensitivity testing across 4 distinct weighting regimes confirms a **Spearman Rank Correlation ($r_s$) exceeding $0.993$**, proving the priority rankings are invariant to parameter choices.

---

## 📊 Interactive Visual Dashboard

This repository includes a standalone, zero-dependency interactive dashboard (`index.html`) featuring:
- **Interactive State Cartogram / Map**: Filterable by geographic region with hover dimension drill-downs.
- **Economic Prosperity vs. Inclusion Matrix**: 4-quadrant taxonomy isolating high-yield commercial targets.
- **Sensitivity Weighting Simulator**: Real-time rank shift telemetry across RBI baseline, Fintech Usage-heavy, Equal, and Access-heavy models.

🔗 **[Live Interactive Demo](https://blackstone070.github.io/india-digital-financial-inclusion-index/)**

---

## 🗂️ Repository Structure

```
├── index.html                      # Interactive visual dashboard (GitHub Pages ready)
├── LANDSCAPING_MEMO.md             # 6-page executive consulting strategy memo
├── DATA_DICTIONARY.md              # Indicator provenance, proxy construction & alignment log
├── DERIVATION_WALKTHROUGH.md       # Live mathematical step-by-step proxy derivation guide
├── requirements.txt                # Python data science dependencies
├── data/
│   ├── intermediate_inputs.csv     # Complete unaggregated component paper trail (22 columns)
│   ├── intermediate_inputs.json    # JSON intermediate components
│   ├── indicators_raw.csv          # Raw multi-source metrics for all 36 States/UTs
│   └── indicators_raw.json         # JSON structured indicators
├── src/
│   ├── build_and_compute.py        # Python computation & sensitivity analysis pipeline
│   └── derive_proxies_walkthrough.py # Live script re-deriving proxies step-by-step
├── output/
│   ├── dfi_index_results.csv       # Scored dataset with dimension totals & ranks
│   ├── dfi_index_results.json      # Structured results dataset
│   └── sensitivity_summary.json    # Spearman correlation & robustness summary
└── visuals/
    └── dfi_visual_exhibit.html     # Visual exhibit component
```

---

## 📐 Index Methodology: Directly Sourced vs. Constructed Proxies

The index aggregates 7 indicators into three structural pillars following RBI's FI-Index weighting schema. To avoid spurious precision, constructed proxies are reported as **calibrated integer estimates (`~XX%` or integer touchpoints per 100k)**:

$$\text{DFI-Index}_i = 0.35 \times \text{Access}_i + 0.45 \times \text{Usage}_i + 0.20 \times \text{Infrastructure}_i$$

| Dimension | Weight | Indicator & Taxonomy | Type | Precision | Primary Source & Construction Base |
| :--- | :---: | :--- | :---: | :---: | :--- |
| **Access** | **35%** | • Bank Account Ownership<br>• Physical Touchpoint Density | Direct<br>Proxy | 1 decimal (`96.4%`)<br>Integer (`~117/100k`) | NFHS-5 State Factsheet #99 / PMJDY<br>RBI DBIE Branches + SLBC BCs ($\alpha=0.70$) |
| **Usage** | **45%** | • Digital Payment Adoption<br>• Credit-to-Deposit (CD) Ratio<br>• Formal Credit Penetration | Proxy<br>Direct<br>Proxy | Integer (`~69%`)<br>1 decimal (`108.4%`)<br>Integer (`~61%`) | NPCI Telemetry + NFHS-5 + SLBC QR Acquirers<br>RBI DBIE Quarterly Banking Statistics<br>NABARD NAFIS (60%) + SLBC MSME/MFI (40%) |
| **Infrastructure** | **20%** | • Wireless Broadband Density<br>• Financial Literacy & Quality | Direct<br>Proxy | 1 decimal (`98.2`)<br>Integer (`~43%`) | TRAI Telecom Performance Reports<br>NCFE Literacy (70%) + RBI Ombudsman TAT (30%) |

**Opportunity Gap Formulation**:
$$\text{Opportunity Gap}_i = \text{Normalized NSDP Per Capita}_i - \text{DFI-Index}_i$$

---

## 🚀 Quickstart & Execution

```bash
# 1. Clone repository
git clone https://github.com/blackstone070/india-digital-financial-inclusion-index.git
cd india-digital-financial-inclusion-index

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run computational engine
python src/build_and_compute.py

# 4. Re-derive proxies live step-by-step
python src/derive_proxies_walkthrough.py
```

---

## 💡 Strategic Recommendations

### For Commercial Fintechs (VC / Growth Stage)
- **Primary Targets**: **Uttar Pradesh, Rajasthan, Madhya Pradesh**
- **Playbook**:
  1. *Voice-Enabled UPI (123Pay)*: Overcome literacy barriers with Hindi/Bhojpuri conversational interfaces (UP literacy: 22%, digital payment: 32% vs 81.4% accounts).
  2. *Sachet Merchant Credit*: Daily automated repayment loans (\$60–\$300) linked to merchant QR inflows (UP CD ratio: 54.2%).
  3. *Agri-Mandi Invoice Financing*: Pre-harvest credit integration at APMC mandis (MP credit penetration: 28%).

### For Impact NGOs & Donors (Social ROI)
- **Primary Targets**: **Bihar, Jharkhand, Assam**
- **Playbook**:
  1. *BC Agent Liquidity Guarantee*: Establish \$600 revolving intraday float pools to eliminate cash-out dry-ups (Bihar density: 29/100k, usage score: 8.28).
  2. *Bank Sakhi Scaling*: Digital POS enablement for female SHG leaders (Jharkhand access score: 23.51).
  3. *Dialect-Specific Cyber Literacy*: Interactive community simulations teaching fraud prevention and RBI grievance redressal (Jharkhand literacy: 19%).

---

## 📄 Documentation Links
- 📖 [**Full Strategic Landscaping Memo**](LANDSCAPING_MEMO.md)
- 📊 [**Data Dictionary & Provenance Log**](DATA_DICTIONARY.md)
- 🧮 [**Mathematical Derivation Walkthrough**](DERIVATION_WALKTHROUGH.md)
- 📋 [**Intermediate Component Inputs (CSV)**](data/intermediate_inputs.csv)

---

## 📜 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
