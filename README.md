# Shopee Customer Reviews & Purchase Decision Analysis

**Real-world statistical analysis for a research paper** using Python.

This project examines the relationship between **Online Customer Reviews** and **Purchase Decision** on the Shopee platform through a structured survey analysis.

## Research Focus

The study investigates how different dimensions of customer reviews influence consumer purchase decisions among students.

### Main Constructs

**Customer Reviews (Q1–Q25)**
- Credibility
- Informativeness
- Quantity
- Reviewer Credibility
- Ratings

**Purchase Decision (Q26–Q45)**
- Product Evaluation
- Product Selection
- Purchase Confidence
- Purchase Intention

## Statistical Techniques Used

| Analysis | Purpose |
|---------|---------|
| **Frequency & Percentage** | Demographic and purchase behavior profile |
| **Weighted Mean & Standard Deviation** | Level of agreement on each item and sub-scale |
| **Pearson Product-Moment Correlation** | Strength and direction of relationship between reviews and purchase decision |
| **Simple Linear Regression** | Predictive effect of Customer Reviews on Purchase Decision |
| **Cronbach’s Alpha** | Internal consistency / reliability of the scales |
| **Item Analysis** | Item-total correlations and alpha-if-deleted |

## Key Findings (Pilot Data, N = 40)

- **Customer Reviews** overall mean = **3.33** (Strongly Agree)
- **Purchase Decision** overall mean = **3.33** (Strongly Agree)
- Strong positive correlation between Customer Reviews and Purchase Decision:  
  **r = 0.553**, *p* < .001
- Quantity of reviews showed the strongest relationship with purchase decision (*r* = 0.618)
- Simple linear regression: Customer Reviews significantly predict Purchase Decision  
  (R² = 0.305, F = 16.70, *p* < .001)
- Both main scales showed **Excellent** reliability (Cronbach’s α > 0.90)

## How to Run

1. Install required packages:

```bash
py -3.12 -m pip install pandas numpy scipy statsmodels pingouin openpyxl
```

2. Update the `FILE` path inside `shopee_analysis.py` to point to your Excel data file.

3. Run the script:

```bash
py -3.12 shopee_analysis.py
```

The script will print all results to the console and export an Excel file (`shopee_results.xlsx`) containing every table.

## Tech Stack

- Python 3.12
- pandas, numpy
- scipy
- statsmodels
- pingouin
- openpyxl

---

*This repository contains the analysis code used for a research paper on the influence of online customer reviews on purchase decisions on Shopee.*
