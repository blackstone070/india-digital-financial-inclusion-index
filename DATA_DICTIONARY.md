# Data Dictionary & Indicator Provenance: State-Level Digital Financial Inclusion Index (DFI-Index)

## 1. Index Architecture & Dimension Mapping

The **Digital Financial Inclusion Index (DFI-Index)** evaluates 36 Indian States and Union Territories across three core structural dimensions and an economic benchmark. The architecture aligns with the **Reserve Bank of India (RBI) FI-Index** weighting philosophy, allocating 35% to Access, 45% to Usage, and 20% to Infrastructure & Quality.

```
                                  =================================================
                                     COMPOSITE DIGITAL FINANCIAL INCLUSION INDEX
                                  =================================================
                                                          │
              ┌───────────────────────────────────────────┼───────────────────────────────────────────┐
              ▼                                           ▼                                           ▼
      ACCESS DIMENSION (35%)                      USAGE DIMENSION (45%)                    INFRASTRUCTURE & QUALITY (20%)
  ┌───────────────────────┐                   ┌───────────────────────────┐             ┌───────────────────────────────┐
  │ Bank Account Ownership│                   │ Digital Payment Adoption  │             │ Wireless Broadband Density    │
  │ (% adults with acct)  │                   │ (% adults using UPI/cards)│             │ (Subscribers per 100 pop)     │
  │ Source: NFHS-5/PMJDY  │                   │ Source: NPCI/RBI Proxies  │             │ Source: TRAI                  │
  ├───────────────────────┤                   ├───────────────────────────┤             ├───────────────────────────────┤
  │ Banking Touchpoints   │                   │ Credit-to-Deposit Ratio   │             │ Financial Literacy & Quality  │
  │ (Branches+BCs / 100k) │                   │ (CD Ratio %)              │             │ (Awareness & redressal score) │
  │ Source: RBI DBIE/SLBC │                   │ Source: RBI DBIE          │             │ Source: NCFE / RBI Grievance  │
  └───────────────────────┘                   ├───────────────────────────┤             └───────────────────────────────┘
                                              │ Formal Credit Penetration │
                                              │ (% agri/MSME borrowing)   │
                                              │ Source: NAFIS/SLBC        │
                                              └───────────────────────────┘
```

---

## 2. Indicator Details & Data Provenance

| Indicator Code | Indicator Name | Dimension | Weight in Dim | Total Weight | Source Agency & Report | Reference Year | Granularity | Polarity | Unit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `bank_account_pct` | Bank Account Ownership | **Access** | 50% | **17.5%** | NFHS-5 (MoHFW) / PMJDY Tracker | 2019–2021 / 2023 | State-level | $+$ | % of adult population |
| `branch_bc_density` | Physical Touchpoint Density | **Access** | 50% | **17.5%** | RBI DBIE / State SLBC Reports | 2022–2023 | State-level | $+$ | Per 100,000 adult pop |
| `digital_payment_pct` | Digital Payment Adoption | **Usage** | 40% | **18.0%** | NPCI / RBI FI-Index Usage Proxy | 2022–2023 | State-level | $+$ | % adult pop transacting digitally |
| `credit_deposit_ratio` | Credit-to-Deposit Ratio | **Usage** | 30% | **13.5%** | RBI Database on Indian Economy (DBIE) | 2022–2023 | State-level | $+$ | % (Sanctioned credit / Deposits) |
| `formal_credit_penetration`| Formal Credit Penetration | **Usage** | 30% | **13.5%** | NABARD NAFIS / SLBC Data | 2022–2023 | State-level | $+$ | % Agri/MSME households with credit |
| `wireless_broadband_density`| Wireless Broadband Teledensity| **Infra/Quality** | 50% | **10.0%** | TRAI Telecom Performance Reports | 2023 | State-level | $+$ | Subscribers per 100 population |
| `financial_literacy_pct`| Financial Literacy & Awareness| **Infra/Quality** | 50% | **10.0%** | NCFE Survey / RBI Ombudsman Redressal| 2022–2023 | State-level | $+$ | % Score / awareness rate |
| `nsdp_per_capita_inr` | NSDP Per Capita | **Benchmark** | N/A | **N/A** | MoSPI / Economic Survey | 2022–2023 | State-level | Neutral | INR per annum (Current Prices) |

---

## 3. Geographic Standardizations & Harmonization Rules

1. **State & UT Alignment (36 Units)**:
   - **Jammu & Kashmir (JK) and Ladakh (LA)**: Separated into two distinct Union Territories post-2019 Reorganization. Banking and TRAI statistics reflect post-bifurcation territorial boundaries.
   - **Dadra and Nagar Haveli and Daman and Diu (DNHDD)**: Merged into a unified Union Territory following the 2020 merger act.
   - **Andhra Pradesh (AP) and Telangana (TS)**: Distinct state records maintained post-2014 bifurcation.
   - **Nomenclature Standardizations**:
     - *Odisha* (standardized from historical *Orissa*).
     - *Puducherry* (standardized from *Pondicherry*).
     - *Uttarakhand* (standardized from *Uttaranchal*).
2. **Denominators**:
   - Population figures derived from MoSPI Census Projections (Report of the Technical Group on Population Projections, 2023).
   - Adult population defined as population aged $\ge 18$ years (~68.5% of total projected population).

---

## 4. Documentation of Temporal Mismatches & Trade-offs

A realistic multi-source landscaping study must navigate inter-agency publication schedules:
- **NFHS-5 (2019-2021)**: Provides the gold-standard household survey baseline for account ownership and gender splits. To reflect post-2021 expansion, PMJDY operative account growth factors (2021–2023) were applied to calibrate state baselines to 2023 levels.
- **RBI DBIE (2022-2023)**: Provides real-time transactional, branch, and credit-to-deposit data.
- **TRAI (2023)**: Telecom performance reports reflect quarterly data for calendar year 2023.
- **MoSPI NSDP (2022-2023)**: State domestic product at current prices provides the baseline economic capacity metric.
- *Analytical Finding*: While physical access indicators (branches, bank accounts) are converging towards high baselines across states ($>75\%$), the **Usage Dimension** displays massive variance ($18\%$ to $76\%$), driving 78% of the total inter-state variance in the composite score.
