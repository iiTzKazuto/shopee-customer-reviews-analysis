"""
Shopee study: Online Customer Reviews and Purchase Decision
Frequency and Percentage, Weighted Mean and SD, Pearson Correlation,
Simple Linear Regression, Cronbach's Alpha.

Install once:  py -3.12 -m pip install pandas numpy scipy statsmodels pingouin openpyxl
Run:           click the Run button in VS Code, or  py -3.12 shopee_analysis.py
"""
import os
import warnings
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
import pingouin as pg

warnings.filterwarnings("ignore")
pd.set_option("display.width", 160)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_rows", 200)

# ----------------------------------------------------------------------
# CHANGE THIS LINE to the full path of the Excel file
# (File Explorer: right-click the file > Copy as path, keep the r in front)
# ----------------------------------------------------------------------
FILE = r"D:\pilot_analysis.py\Distri Pilot Testing.xlsx"

# Answer codes used in the Excel file (CHECK that these match how the data was coded)
YEAR_CODES = {1: "First Year", 2: "Second Year", 3: "Third Year", 4: "Fourth Year"}
BOUGHT_CODES = {1: "Yes", 2: "No"}
FREQ_CODES = {1: "Daily", 2: "Weekly", 3: "Occasionally", 4: "Rarely"}

df = pd.read_excel(FILE)

# ---------- profile columns (columns 2, 3, 4 in the file) ----------
profile = {"Year level": (df.columns[1], YEAR_CODES),
           "Purchased on Shopee": (df.columns[2], BOUGHT_CODES),
           "Purchase frequency": (df.columns[3], FREQ_CODES)}

# ---------- rating columns: every column after the profile that has data ----------
# (blank spacer columns are dropped automatically)
raw_items = df.iloc[:, 4:].dropna(axis=1, how="all")
if raw_items.shape[1] != 45:
    raise SystemExit(f"Expected 45 rating columns but found {raw_items.shape[1]}. Check the file.")
item_text = {}
for i, c in enumerate(raw_items.columns, start=1):
    txt = str(c)
    item_text[f"Q{i}"] = txt[txt.find("[") + 1:txt.rfind("]")].strip() if "[" in txt else "(header missing in Excel)"
items = raw_items.apply(pd.to_numeric, errors="coerce")
items.columns = [f"Q{i}" for i in range(1, 46)]

def cols(a, b):
    return [f"Q{i}" for i in range(a, b + 1)]

sub_scales = {
    # Section II: Customer Reviews
    "Credibility": (1, 5), "Informativeness": (6, 10), "Quantity": (11, 15),
    "Reviewer Credibility": (16, 20), "Ratings": (21, 25),
    # Section III: Purchase Decision
    "Product Evaluation": (26, 30), "Product Selection": (31, 35),
    "Purchase Confidence": (36, 40), "Purchase Intention": (41, 45),
}
main_scales = {
    "CUSTOMER REVIEWS (Q1 to Q25)": (1, 25),
    "PURCHASE DECISION (Q26 to Q45)": (26, 45),
}

# 4-point scale: 1 = Strongly Disagree, 2 = Disagree, 3 = Agree, 4 = Strongly Agree
def interpret(m):
    if m >= 3.26: return "Strongly Agree"
    if m >= 2.51: return "Agree"
    if m >= 1.76: return "Disagree"
    return "Strongly Disagree"

def title(t):
    print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78)

results = {}
N = len(df)
print(f"Respondents: {N}    Missing rating answers: {int(items.isna().sum().sum())}")
bad = ((items < 1) | (items > 4)).sum().sum()
if bad:
    print(f"WARNING: {int(bad)} rating answers are outside 1 to 4. Check the data.")

# ======================================================================
# 1. FREQUENCY AND PERCENTAGE
# ======================================================================
title("1. FREQUENCY AND PERCENTAGE")
prows = []
for label, (col, codes) in profile.items():
    freq = df[col].map(codes).fillna("Other / unlabeled").value_counts()
    order = [v for v in codes.values() if v in freq.index] + [v for v in freq.index if v not in codes.values()]
    freq = freq.reindex(order)
    t = pd.DataFrame({"Frequency": freq.astype(int), "Percentage": (freq / freq.sum() * 100).round(2)})
    t.loc["Total"] = [int(freq.sum()), 100.0]
    t["Frequency"] = t["Frequency"].astype(int)
    t.index.name = None
    print(f"\n{label}:")
    print(t)
    for cat, row in t.iterrows():
        prows.append([label, cat, int(row["Frequency"]), row["Percentage"]])
results["1 Frequency"] = pd.DataFrame(prows, columns=["Variable", "Category", "Frequency", "Percentage"])

# ======================================================================
# 2. WEIGHTED MEAN AND STANDARD DEVIATION (weights 1 to 4)
#    Weighted mean = sum(f x w) / N
# ======================================================================
title("2. WEIGHTED MEAN AND STANDARD DEVIATION")
wm_all = []
for name, (a, b) in sub_scales.items():
    rows = []
    for c in cols(a, b):
        f = items[c].value_counts().reindex([1, 2, 3, 4], fill_value=0)
        w = np.array([1, 2, 3, 4])
        wm = (f.values * w).sum() / f.sum()
        sd = np.sqrt((f.values * (w - wm) ** 2).sum() / (f.sum() - 1))
        rows.append([c, round(wm, 2), round(sd, 2), interpret(wm)])
    part = items[cols(a, b)]
    overall = part.values.mean()
    rows.append([f"OVERALL {name}", round(overall, 2), round(part.mean(axis=1).std(ddof=1), 2), interpret(overall)])
    t = pd.DataFrame(rows, columns=["Item", "Weighted Mean", "SD", "Interpretation"])
    print(f"\n{name}")
    print(t.to_string(index=False))
    t.insert(0, "Sub-scale", name)
    t["Item text"] = t["Item"].map(item_text).fillna("")
    wm_all.append(t)
results["2 Weighted Mean"] = pd.concat(wm_all, ignore_index=True)

print("\nMAIN VARIABLES")
mrows = []
for name, (a, b) in main_scales.items():
    part = items[cols(a, b)]
    m = part.values.mean()
    mrows.append([name, round(m, 2), round(part.mean(axis=1).std(ddof=1), 2), interpret(m)])
main_t = pd.DataFrame(mrows, columns=["Variable", "Weighted Mean", "SD", "Interpretation"])
print(main_t.to_string(index=False))
results["2b Main Variables"] = main_t

# scale scores per respondent
df["Reviews"] = items[cols(1, 25)].mean(axis=1)
df["Decision"] = items[cols(26, 45)].mean(axis=1)
for name, (a, b) in sub_scales.items():
    df[name] = items[cols(a, b)].mean(axis=1)

# ======================================================================
# 3. PEARSON PRODUCT-MOMENT CORRELATION
# ======================================================================
def strength_of(r):
    ar = abs(r)
    return ("negligible" if ar < .10 else "weak" if ar < .30 else "moderate" if ar < .50
            else "strong" if ar < .70 else "very strong")

title("3. PEARSON PRODUCT-MOMENT CORRELATION")
r, p = stats.pearsonr(df["Reviews"], df["Decision"])
print("Customer Reviews and Purchase Decision")
print(f"r = {r:.3f}, p = {p:.4g}, N = {N}")
print(f"Interpretation: {strength_of(r)} {'positive' if r > 0 else 'negative'} correlation, "
      f"{'significant' if p < .05 else 'not significant'} at the .05 level")

print("\nEach Customer Reviews dimension and Purchase Decision")
crow = [["Customer Reviews (overall)", round(r, 3), round(p, 4), N, f"{strength_of(r)} {'positive' if r > 0 else 'negative'}",
         "Significant" if p < .05 else "Not significant"]]
for name in ["Credibility", "Informativeness", "Quantity", "Reviewer Credibility", "Ratings"]:
    rr, pp = stats.pearsonr(df[name], df["Decision"])
    crow.append([name, round(rr, 3), round(pp, 4), N, f"{strength_of(rr)} {'positive' if rr > 0 else 'negative'}",
                 "Significant" if pp < .05 else "Not significant"])
corr_t = pd.DataFrame(crow, columns=["Variable (with Purchase Decision)", "r", "p", "N", "Strength", "Result at .05"])
print(corr_t.to_string(index=False))
results["3 Pearson"] = corr_t

# ======================================================================
# 4. SIMPLE LINEAR REGRESSION (Customer Reviews predicts Purchase Decision)
# ======================================================================
title("4. SIMPLE LINEAR REGRESSION")
X = sm.add_constant(df["Reviews"])
reg = sm.OLS(df["Decision"], X).fit()
print(reg.summary())
beta = reg.params["Reviews"] * df["Reviews"].std(ddof=1) / df["Decision"].std(ddof=1)
print("\nSPSS-style summary")
print(f"R = {np.sqrt(reg.rsquared):.3f}   R Square = {reg.rsquared:.3f}   Adjusted R Square = {reg.rsquared_adj:.3f}")
print(f"ANOVA: F({int(reg.df_model)}, {int(reg.df_resid)}) = {reg.fvalue:.3f}, p = {reg.f_pvalue:.4g}")
print(f"B = {reg.params['Reviews']:.3f}   Std. Error = {reg.bse['Reviews']:.3f}   "
      f"Beta = {beta:.3f}   t = {reg.tvalues['Reviews']:.3f}   p = {reg.pvalues['Reviews']:.4g}")
sign = "+" if reg.params["Reviews"] >= 0 else "-"
print(f"Equation: Purchase Decision = {reg.params['const']:.3f} {sign} {abs(reg.params['Reviews']):.3f} (Customer Reviews)")
results["4 Regression"] = pd.DataFrame([
    ["Constant", round(reg.params["const"], 3), round(reg.bse["const"], 3), np.nan,
     round(reg.tvalues["const"], 3), round(reg.pvalues["const"], 4)],
    ["Customer Reviews", round(reg.params["Reviews"], 3), round(reg.bse["Reviews"], 3),
     round(beta, 3), round(reg.tvalues["Reviews"], 3), round(reg.pvalues["Reviews"], 4)]],
    columns=["Predictor", "B", "Std. Error", "Beta", "t", "p"])
results["4b Model Summary"] = pd.DataFrame([[round(np.sqrt(reg.rsquared), 3), round(reg.rsquared, 3),
    round(reg.rsquared_adj, 3), round(reg.fvalue, 3), round(reg.f_pvalue, 4)]],
    columns=["R", "R Square", "Adjusted R Square", "F", "p"])

# ======================================================================
# 5. CRONBACH'S ALPHA
# ======================================================================
def alpha_level(a):
    return ("Excellent" if a >= .90 else "Good" if a >= .80 else "Acceptable" if a >= .70
            else "Questionable" if a >= .60 else "Poor" if a >= 0 else "Negative")

title("5. CRONBACH'S ALPHA")
arows = []
for name, (a, b) in {**sub_scales, **main_scales}.items():
    al, ci = pg.cronbach_alpha(data=items[cols(a, b)])
    arows.append([name, b - a + 1, round(al, 3), f"{ci[0]:.2f} to {ci[1]:.2f}", alpha_level(al),
                  "PASS" if al >= .70 else "FAIL"])
alpha_t = pd.DataFrame(arows, columns=["Scale", "Items", "Alpha", "95% CI", "Level", "Result"])
print(alpha_t.to_string(index=False))
results["5 Cronbach Alpha"] = alpha_t

print("\nITEM ANALYSIS (item-total correlation should be .30 or higher)")
irows = []
for name, (a, b) in sub_scales.items():
    sc = items[cols(a, b)]
    for c in sc.columns:
        rest = sc.drop(columns=c)
        rr = sc[c].corr(rest.sum(axis=1))
        ad, _ = pg.cronbach_alpha(data=rest)
        irows.append([name, c, round(sc[c].mean(), 2), round(sc[c].std(), 2),
                      round(rr, 2), round(ad, 3), "Yes" if rr >= .30 else "No"])
item_t = pd.DataFrame(irows, columns=["Sub-scale", "Item", "Mean", "SD", "Item-total r",
                                      "Alpha if deleted", "r >= .30?"])
print(item_t.to_string(index=False))
item_t["Item text"] = item_t["Item"].map(item_text)
results["5b Item Analysis"] = item_t

# ======================================================================
# SAVE ALL TABLES TO EXCEL (same folder as the data file)
# ======================================================================
out_path = os.path.join(os.path.dirname(os.path.abspath(FILE)), "shopee_results.xlsx")
try:
    with pd.ExcelWriter(out_path) as w:
        for sheet, t in results.items():
            t.to_excel(w, sheet_name=sheet[:31], index=False)
    print(f"\nAll tables saved to: {out_path}")
except PermissionError:
    print("\nCould not save shopee_results.xlsx. Close it if it is open in Excel and run again.")
