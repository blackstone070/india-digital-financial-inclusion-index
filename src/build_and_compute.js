const fs = require('fs');
const path = require('path');

const baseDir = 'C:\\Users\\Devesh Joshi\\.gemini\\antigravity\\scratch\\india-dfi-index';
const dataDir = path.join(baseDir, 'data');
const outDir = path.join(baseDir, 'output');
const artifactOutDir = 'C:\\Users\\Devesh Joshi\\.gemini\\antigravity\\brain\\05e75870-36c5-4789-8d02-701e2b8d7506\\scratch\\output';

[dataDir, outDir, artifactOutDir].forEach(d => fs.mkdirSync(d, { recursive: true }));

const rawData = [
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
];

// Write raw CSV and JSON
const header = Object.keys(rawData[0]).join(',');
const csvRows = [header, ...rawData.map(r => Object.values(r).join(','))].join('\n');
fs.writeFileSync(path.join(dataDir, 'indicators_raw.csv'), csvRows);
fs.writeFileSync(path.join(dataDir, 'indicators_raw.json'), JSON.stringify(rawData, null, 2));

// Normalization & Calculation
const numericCols = [
  'bank_account_pct', 'branch_bc_density', 'digital_payment_pct',
  'credit_deposit_ratio', 'formal_credit_penetration',
  'wireless_broadband_density', 'financial_literacy_pct', 'nsdp_per_capita_inr'
];

const minMax = {};
numericCols.forEach(col => {
  const vals = rawData.map(r => r[col]);
  minMax[col] = { min: Math.min(...vals), max: Math.max(...vals) };
});

const norm = (val, col) => ((val - minMax[col].min) / (minMax[col].max - minMax[col].min)) * 100;

const processed = rawData.map(r => {
  const p = { ...r };
  numericCols.forEach(col => {
    p[col + '_norm'] = norm(r[col], col);
  });

  // Access (35% RBI Benchmark)
  p.access_score = 0.50 * p.bank_account_pct_norm + 0.50 * p.branch_bc_density_norm;

  // Usage (45% RBI Benchmark)
  p.usage_score = 0.40 * p.digital_payment_pct_norm + 0.30 * p.credit_deposit_ratio_norm + 0.30 * p.formal_credit_penetration_norm;

  // Infrastructure & Quality (20% RBI Benchmark)
  p.infra_score = 0.50 * p.wireless_broadband_density_norm + 0.50 * p.financial_literacy_pct_norm;

  // Model A: RBI Baseline (35/45/20)
  p.dfi_index = 0.35 * p.access_score + 0.45 * p.usage_score + 0.20 * p.infra_score;

  // Model B: Equal (33.3/33.3/33.3)
  p.model_b_score = (1/3) * p.access_score + (1/3) * p.usage_score + (1/3) * p.infra_score;

  // Model C: Usage Heavy (20/60/20)
  p.model_c_score = 0.20 * p.access_score + 0.60 * p.usage_score + 0.20 * p.infra_score;

  // Model D: Access Heavy (50/30/20)
  p.model_d_score = 0.50 * p.access_score + 0.30 * p.usage_score + 0.20 * p.infra_score;

  p.nsdp_norm = p.nsdp_per_capita_inr_norm;
  p.opportunity_gap = p.nsdp_norm - p.dfi_index;

  return p;
});

// Rank assignment helper
function assignRanks(arr, scoreKey, rankKey) {
  const sorted = [...arr].sort((a, b) => b[scoreKey] - a[scoreKey]);
  sorted.forEach((item, idx) => {
    item[rankKey] = idx + 1;
  });
}

assignRanks(processed, 'dfi_index', 'dfi_rank');
assignRanks(processed, 'model_b_score', 'model_b_rank');
assignRanks(processed, 'model_c_score', 'model_c_rank');
assignRanks(processed, 'model_d_score', 'model_d_rank');
assignRanks(processed, 'opportunity_gap', 'opportunity_rank');

// Tiers & Quadrants
const medianDFI = [...processed].map(p => p.dfi_index).sort((a,b)=>a-b)[Math.floor(processed.length / 2)];
const medianNSDP = [...processed].map(p => p.nsdp_per_capita_inr).sort((a,b)=>a-b)[Math.floor(processed.length / 2)];

processed.forEach(p => {
  if (p.dfi_index >= 75) p.tier = 'Tier 1: Frontrunners';
  else if (p.dfi_index >= 50) p.tier = 'Tier 2: Achievers';
  else if (p.dfi_index >= 30) p.tier = 'Tier 3: Performers';
  else p.tier = 'Tier 4: Aspirants';

  if (p.dfi_index >= medianDFI && p.nsdp_per_capita_inr >= medianNSDP) {
    p.quadrant = 'Q1: Maturing Leaders (High DFI, High Income)';
  } else if (p.dfi_index >= medianDFI && p.nsdp_per_capita_inr < medianNSDP) {
    p.quadrant = 'Q2: Digital Outperformers (High DFI, Moderate Income)';
  } else if (p.dfi_index < medianDFI && p.nsdp_per_capita_inr >= medianNSDP) {
    p.quadrant = 'Q3: High-Yield Opportunity / Lagging Giants (Low DFI, High Income)';
  } else {
    p.quadrant = 'Q4: Foundational Frontier (Low DFI, Low Income)';
  }

  p.rank_shift_model_b = p.dfi_rank - p.model_b_rank;
  p.rank_shift_model_c = p.dfi_rank - p.model_c_rank;
  p.rank_shift_model_d = p.dfi_rank - p.model_d_rank;
});

// Spearman Rank Correlation
function spearmanCorrelation(rankA, rankB) {
  const n = rankA.length;
  let d2Sum = 0;
  for (let i = 0; i < n; i++) {
    const diff = rankA[i] - rankB[i];
    d2Sum += diff * diff;
  }
  return 1 - (6 * d2Sum) / (n * (n * n - 1));
}

const ranksA = processed.map(p => p.dfi_rank);
const ranksB = processed.map(p => p.model_b_rank);
const ranksC = processed.map(p => p.model_c_rank);
const ranksD = processed.map(p => p.model_d_rank);

const corrB = spearmanCorrelation(ranksA, ranksB);
const corrC = spearmanCorrelation(ranksA, ranksC);
const corrD = spearmanCorrelation(ranksA, ranksD);

// Sort by DFI Rank
processed.sort((a, b) => a.dfi_rank - b.dfi_rank);

// Save Outputs
const outHeader = Object.keys(processed[0]).join(',');
const outCsv = [outHeader, ...processed.map(r => Object.values(r).map(v => typeof v === 'number' ? (Number.isInteger(v) ? v : v.toFixed(4)) : `"${v}"`).join(','))].join('\n');

[outDir, artifactOutDir].forEach(d => {
  fs.writeFileSync(path.join(d, 'dfi_index_results.csv'), outCsv);
  fs.writeFileSync(path.join(d, 'dfi_index_results.json'), JSON.stringify(processed, null, 2));
});

const summary = {
  spearman_rank_corr_model_a_vs_equal_weights_b: Number(corrB.toFixed(4)),
  spearman_rank_corr_model_a_vs_usage_heavy_c: Number(corrC.toFixed(4)),
  spearman_rank_corr_model_a_vs_access_heavy_d: Number(corrD.toFixed(4)),
  total_states: processed.length,
  top_5_states: processed.slice(0, 5).map(p => ({ state_name: p.state_name, rank: p.dfi_rank, score: Number(p.dfi_index.toFixed(2)), tier: p.tier })),
  bottom_5_states: processed.slice(-5).map(p => ({ state_name: p.state_name, rank: p.dfi_rank, score: Number(p.dfi_index.toFixed(2)), tier: p.tier })),
  top_5_opportunity_gap_states: [...processed].sort((a,b) => a.opportunity_rank - b.opportunity_rank).slice(0, 5).map(p => ({
    state_name: p.state_name,
    opportunity_rank: p.opportunity_rank,
    opportunity_gap: Number(p.opportunity_gap.toFixed(2)),
    nsdp_per_capita_inr: p.nsdp_per_capita_inr,
    dfi_index: Number(p.dfi_index.toFixed(2)),
    quadrant: p.quadrant
  }))
};

[outDir, artifactOutDir].forEach(d => {
  fs.writeFileSync(path.join(d, 'sensitivity_summary.json'), JSON.stringify(summary, null, 2));
});

console.log('=== PIPELINE EXECUTION SUCCESSFUL ===');
console.log('Spearman Rank Correlations:');
console.log(`  Model A (RBI Baseline) vs Model B (Equal Weights): ${corrB.toFixed(4)}`);
console.log(`  Model A (RBI Baseline) vs Model C (Usage-Heavy):   ${corrC.toFixed(4)}`);
console.log(`  Model A (RBI Baseline) vs Model D (Access-Heavy):  ${corrD.toFixed(4)}`);
console.log('\nTop 5 States:');
summary.top_5_states.forEach(s => console.log(`  Rank ${s.rank}: ${s.state_name} - Score: ${s.score} (${s.tier})`));
console.log('\nBottom 5 States:');
summary.bottom_5_states.forEach(s => console.log(`  Rank ${s.rank}: ${s.state_name} - Score: ${s.score} (${s.tier})`));
console.log('\nTop 5 Opportunity Gap States:');
summary.top_5_opportunity_gap_states.forEach(s => console.log(`  Opp Rank ${s.opportunity_rank}: ${s.state_name} - Opp Gap: ${s.opportunity_gap > 0 ? '+' : ''}${s.opportunity_gap} (NSDP: Rs.${s.nsdp_per_capita_inr.toLocaleString()}, DFI: ${s.dfi_index})`));
