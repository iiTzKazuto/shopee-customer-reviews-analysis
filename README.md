# Shopee Customer Reviews & Purchase Decision Analysis

**Real-world statistical analysis for a research paper** using Python.

This project examines the relationship between **Online Customer Reviews** and **Purchase Decision** on the Shopee platform through a structured survey analysis (Pilot Testing, N = 40).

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

---

## 1. Frequency and Percentage

### Year Level
| Category     | Frequency | Percentage |
|--------------|-----------|------------|
| First Year   | 12        | 30.0%      |
| Second Year  | 8         | 20.0%      |
| Third Year   | 10        | 25.0%      |
| Fourth Year  | 10        | 25.0%      |
| **Total**    | **40**    | **100.0%** |

### Purchased on Shopee
| Category | Frequency | Percentage |
|----------|-----------|------------|
| Yes      | 40        | 100.0%     |
| **Total**| **40**    | **100.0%** |

### Purchase Frequency
| Category     | Frequency | Percentage |
|--------------|-----------|------------|
| Weekly       | 12        | 30.0%      |
| Occasionally | 22        | 55.0%      |
| Rarely       | 6         | 15.0%      |
| **Total**    | **40**    | **100.0%** |

---

## 2. Weighted Mean and Standard Deviation

*Scale: 1 = Strongly Disagree · 2 = Disagree · 3 = Agree · 4 = Strongly Agree*  
*Interpretation: ≥ 3.26 Strongly Agree · 2.51–3.25 Agree · 1.76–2.50 Disagree · ≤ 1.75 Strongly Disagree*

### Credibility
| Item | Weighted Mean | SD   | Interpretation |
|------|---------------|------|----------------|
| Q1   | 3.12          | 0.65 | Agree          |
| Q2   | 3.08          | 0.57 | Agree          |
| Q3   | 3.18          | 0.71 | Agree          |
| Q4   | 3.18          | 0.71 | Agree          |
| Q5   | 3.38          | 0.67 | Strongly Agree |
| **Overall** | **3.18** | **0.48** | **Agree** |

### Informativeness
| Item | Weighted Mean | SD   | Interpretation |
|------|---------------|------|----------------|
| Q6   | 3.60          | 0.50 | Strongly Agree |
| Q7   | 3.25          | 0.67 | Agree          |
| Q8   | 3.45          | 0.68 | Strongly Agree |
| Q9   | 3.40          | 0.67 | Strongly Agree |
| Q10  | 3.15          | 0.58 | Agree          |
| **Overall** | **3.37** | **0.43** | **Strongly Agree** |

### Quantity
| Item | Weighted Mean | SD   | Interpretation |
|------|---------------|------|----------------|
| Q11  | 3.50          | 0.68 | Strongly Agree |
| Q12  | 3.52          | 0.68 | Strongly Agree |
| Q13  | 3.18          | 0.78 | Agree          |
| Q14  | 3.28          | 0.85 | Strongly Agree |
| Q15  | 3.48          | 0.88 | Strongly Agree |
| **Overall** | **3.39** | **0.64** | **Strongly Agree** |

### Reviewer Credibility
| Item | Weighted Mean | SD   | Interpretation |
|------|---------------|------|----------------|
| Q16  | 3.32          | 0.76 | Strongly Agree |
| Q17  | 3.32          | 0.66 | Strongly Agree |
| Q18  | 3.30          | 0.72 | Strongly Agree |
| Q19  | 3.38          | 0.87 | Strongly Agree |
| Q20  | 3.32          | 0.76 | Strongly Agree |
| **Overall** | **3.33** | **0.63** | **Strongly Agree** |

### Ratings
| Item | Weighted Mean | SD   | Interpretation |
|------|---------------|------|----------------|
| Q21  | 3.35          | 0.86 | Strongly Agree |
| Q22  | 3.35          | 0.77 | Strongly Agree |
| Q23  | 3.35          | 0.48 | Strongly Agree |
| Q24  | 3.42          | 0.68 | Strongly Agree |
| Q25  | 3.35          | 0.66 | Strongly Agree |
| **Overall** | **3.36** | **0.57** | **Strongly Agree** |

### Product Evaluation
| Item | Weighted Mean | SD   | Interpretation |
|------|---------------|------|----------------|
| Q26  | 3.35          | 0.48 | Strongly Agree |
| Q27  | 3.35          | 0.74 | Strongly Agree |
| Q28  | 3.22          | 0.83 | Agree          |
| Q29  | 3.42          | 0.75 | Strongly Agree |
| Q30  | 3.48          | 0.51 | Strongly Agree |
| **Overall** | **3.36** | **0.51** | **Strongly Agree** |

### Product Selection
| Item | Weighted Mean | SD   | Interpretation |
|------|---------------|------|----------------|
| Q31  | 3.25          | 0.63 | Agree          |
| Q32  | 3.25          | 0.54 | Agree          |
| Q33  | 3.20          | 0.76 | Agree          |
| Q34  | 3.20          | 0.69 | Agree          |
| Q35  | 3.32          | 0.66 | Strongly Agree |
| **Overall** | **3.24** | **0.50** | **Agree** |

### Purchase Confidence
| Item | Weighted Mean | SD   | Interpretation |
|------|---------------|------|----------------|
| Q36  | 3.50          | 0.51 | Strongly Agree |
| Q37  | 3.42          | 0.68 | Strongly Agree |
| Q38  | 3.58          | 0.50 | Strongly Agree |
| Q39  | 3.22          | 0.70 | Agree          |
| Q40  | 3.32          | 0.66 | Strongly Agree |
| **Overall** | **3.41** | **0.50** | **Strongly Agree** |

### Purchase Intention
| Item | Weighted Mean | SD   | Interpretation |
|------|---------------|------|----------------|
| Q41  | 3.28          | 0.85 | Strongly Agree |
| Q42  | 3.32          | 0.73 | Strongly Agree |
| Q43  | 3.20          | 0.76 | Agree          |
| Q44  | 3.52          | 0.60 | Strongly Agree |
| Q45  | 3.10          | 0.67 | Agree          |
| **Overall** | **3.28** | **0.58** | **Strongly Agree** |

### Main Variables
| Variable                          | Weighted Mean | SD   | Interpretation |
|-----------------------------------|---------------|------|----------------|
| **CUSTOMER REVIEWS (Q1 to Q25)**   | **3.33**      | 0.48 | Strongly Agree |
| **PURCHASE DECISION (Q26 to Q45)** | **3.33**      | 0.45 | Strongly Agree |

---

## 3. Pearson Product-Moment Correlation

**Customer Reviews and Purchase Decision**  
r = **0.553**, p = **0.000218**, N = 40  
Interpretation: **Strong positive correlation**, significant at the .05 level

| Variable (with Purchase Decision) | r     | p      | N  | Strength         | Result at .05   |
|-----------------------------------|-------|--------|----|------------------|-----------------|
| Customer Reviews (overall)        | 0.553 | 0.0002 | 40 | Strong positive  | Significant     |
| Credibility                       | 0.429 | 0.0058 | 40 | Moderate positive| Significant     |
| Informativeness                   | 0.391 | 0.0127 | 40 | Moderate positive| Significant     |
| Quantity                          | 0.618 | 0.0000 | 40 | Strong positive  | Significant     |
| Reviewer Credibility              | 0.514 | 0.0007 | 40 | Strong positive  | Significant     |
| Ratings                           | 0.423 | 0.0066 | 40 | Moderate positive| Significant     |

---

## 4. Simple Linear Regression

**Dependent Variable:** Purchase Decision  
**Independent Variable:** Customer Reviews

| Statistic              | Value   |
|------------------------|---------|
| R                      | 0.553   |
| R Square               | 0.305   |
| Adjusted R Square      | 0.287   |
| F(1, 38)               | 16.70   |
| p (F-statistic)        | 0.000218|

| Predictor          | B     | Std. Error | Beta  | t     | p     |
|--------------------|-------|------------|-------|-------|-------|
| Constant           | 1.591 | 0.429      | —     | 3.708 | 0.001 |
| Customer Reviews   | 0.522 | 0.128      | 0.553 | 4.087 | 0.000 |

**Regression Equation:**  
Purchase Decision = 1.591 + 0.522 (Customer Reviews)

---

## 5. Cronbach’s Alpha (Reliability)

| Scale                          | Items | Alpha | 95% CI       | Level     | Result |
|--------------------------------|-------|-------|--------------|-----------|--------|
| Credibility                    | 5     | 0.767 | 0.63–0.86    | Acceptable| PASS   |
| Informativeness                | 5     | 0.733 | 0.58–0.84    | Acceptable| PASS   |
| Quantity                       | 5     | 0.880 | 0.81–0.93    | Good      | PASS   |
| Reviewer Credibility           | 5     | 0.882 | 0.81–0.93    | Good      | PASS   |
| Ratings                        | 5     | 0.869 | 0.79–0.92    | Good      | PASS   |
| Product Evaluation             | 5     | 0.809 | 0.69–0.89    | Good      | PASS   |
| Product Selection              | 5     | 0.818 | 0.71–0.89    | Good      | PASS   |
| Purchase Confidence            | 5     | 0.874 | 0.80–0.93    | Good      | PASS   |
| Purchase Intention             | 5     | 0.853 | 0.77–0.92    | Good      | PASS   |
| **CUSTOMER REVIEWS (Q1–Q25)**   | **25**| **0.952** | **0.93–0.97** | **Excellent** | **PASS** |
| **PURCHASE DECISION (Q26–Q45)** | **20**| **0.939** | **0.91–0.96** | **Excellent** | **PASS** |

---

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

*This repository contains the analysis code and results used for a research paper on the influence of online customer reviews on purchase decisions on Shopee.*
