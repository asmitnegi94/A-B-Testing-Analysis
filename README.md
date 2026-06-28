# 📊 Marketing A/B Testing Analysis using Power BI & Python

## Overview
This project analyzes the effectiveness of a marketing campaign using **A/B Testing**. Users were randomly assigned to either:
 **Ad Group** – shown advertisements
 **PSA Group** – shown a Public Service Announcement (control group)
The objective was to determine whether advertisements significantly increased conversions compared to the control group.

---------------------------------------

## Project Objectives

* Compare conversion rates between Ad and PSA groups.
* Measure the incremental impact of advertisements.
* Validate results using statistical hypothesis testing.
* Build an interactive Power BI dashboard for business decision-making.

-------------------

## Tools & Technologies

* **Power BI** – Dashboard Development
* **Python (Pandas, SciPy)** – Statistical Analysis
* **DAX** – KPI Calculations
* **Excel / CSV** – Data Preparation & Cleaning

-------------

## Dataset

The dataset contains approximately **588,000 users** and includes:

* User ID
* Test Group (Ad / PSA)
* Converted (Yes/No)
* Total Ads Viewed
* Most Ads Day
* Most Ads Hour

---

## Dashboard KPIs

* Total Users
* Total Ad Impressions
* Total Conversions
* Conversion Rate
* Relative Lift (%)
* Z Score
* P Value
* Statistical Significance

-----------

## Statistical Method

A **Two-Proportion Z-Test** was performed to determine whether the difference in conversion rates between the Ad group and the PSA group was statistically significant.

### Results

* **Z Score:** 7.37
* **P Value:** < 0.0001
* **Statistically Significant:** Yes

These results indicate that the improvement in conversion rate is extremely unlikely to have occurred by chance.

-----------------------

## Key Insights

* Advertisements achieved a higher conversion rate than the PSA group.
* Relative Lift of approximately **43%** demonstrates strong incremental business value.
* The campaign performed best during **Monday and Tuesday afternoons** and **Sunday evenings**.
* Conversion gains plateaued after high ad exposure, suggesting diminishing returns.

---

## Business Recommendations

* Scale the advertising campaign with confidence.
* Prioritize high-performing time slots.
* Limit excessive ad frequency to reduce wasted spend.
* Monitor campaign performance with continuous A/B testing.

---

## Project Structure

```text
Dashboard/
Dataset/
Python/
Report/
Images/
README.md
```

---

## Skills Demonstrated

* A/B Testing
* Statistical Analysis
* Hypothesis Testing
* Data Visualization
* Power BI
* Python
* DAX
* Business Intelligence
* Data Storytelling

## Author

**Asmit Negi**

If you found this project helpful, feel free to star ⭐ the repository.
