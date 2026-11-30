# DSA210-Project

**Academic Exam Periods and Physical Activity**

DSA 210 – Introduction to Data Science Course Project

Sabancı University

**Motivation**

As a university student interested in sports and physical activity, I was curious about how my daily activity changes during different academic periods. I initially expected to walk less during exam months because of the additional time spent in IC and sitting for long periods.

Then I remembered that Apple Health had been recording my daily steps for nearly four years, I decided to investigate if my assumption was accurate by actual data.

The main purpose of this project is to determine whether there is a statistically significant difference between my daily step counts during exam months and regular academic months. I also wanted to explore how my physical activity has changed over the years and during summer breaks.

**Dataset and Data Preparation**

The dataset comes from my personal Apple Health records between January 7, 2023, and November 29, 2026.

| Dataset Information | Value |
|---|---|
| Total daily observations | 1,423 |
| Academic period observations | 1,186 |
| Number of variables | 6 |
| Missing values | 0 |
| Duplicate dates | 0 |
| Missing calendar dates | 0 |

The original data was exported in XML format. I used Python to extract the step count records and convert them into CSV format.

Only included iPhone records to avoid double counting steps by excluding counts counted by Apple Watch. Individual records were combined into daily totals, and the final incomplete day was excluded.

The dataset contains six variables: date, daily step count, year, month, weekday and academic period.

The processed dataset is available in [daily_steps.csv](daily_steps.csv), and the data extraction code can be found in [step_counts.py](step_counts.py).

Since I started studying at Sabancı University in September 2023, I excluded earlier observations from the academic period comparisons. However, I kept them for the general exploratory analysis.

Based on my academic experience, I divided the months into three groups:

| Period | Months |
|---|---|
| Exam months | January, April, June, November |
| Regular months | February, March, May, September, October, December |
| Summer break | July, August |

This classification is based on approximate exam periods rather than exact examination dates.

**Exploratory Data Analysis**

Before conducting hypothesis tests, I examined the general characteristics of my daily step count data.

| Statistic | Daily Steps |
|---|---|
| Mean | 7,786.91 |
| Median | 7,697 |
| Standard deviation | 4,522.80 |
| Minimum | 113 |
| First quartile | 4,358.5 |
| Third quartile | 10,489.5 |
| Maximum | 27,519 |

**Distribution of Daily Step Counts**

![Daily Step Distribution](step_distribution.png)

The histogram shows a slightly right-skewed distribution. The mean and median are relatively close, but there are also several days with unusually high step counts.

The standard deviation indicates that my physical activity varies considerably from day to day.

**Monthly Activity Analysis**

![Monthly Activity](monthly_steps.png)

An interesting observation is that January has the lowest average daily step count, while November has the highest.

Both are classified as exam months. This suggests that academic workload may not be the only factor associated with my physical activity.

**Yearly Activity Analysis**

![Yearly Activity](yearly_steps.png)

| Year | Average Daily Steps |
|---|---|
| 2023 | 6,797 |
| 2024 | 7,717 |
| 2025 | 8,183 |
| 2026 | 8,496 |

My average daily step count increased each year during the observed period. The average in 2026 was approximately 25% higher than in 2023.

However, the first and last years do not cover complete calendar years, which should be considered when interpreting this increase.

**Comparison of Academic Periods**

![Academic Period Comparison](academic_period_boxplot.png)

| Period | Days | Mean | Median | Standard Deviation |
|---|---|---|---|---|
| Exam months | 392 | 8,464.41 | 8,538.5 | 4,270.98 |
| Regular months | 608 | 8,554.96 | 8,257 | 4,339.51 |
| Summer break | 186 | 7,593.17 | 6,931 | 4,888.51 |

The box plot shows that exam months and regular months have relatively similar distributions.

Summer breaks have the lowest average and median step counts; on the other hand, have a greater variability.

However, comparing averages and distributions alone is not enough to determine whether these differences are statistically significant.

**Hypothesis Testing**

I used a significance level of 0.05 for the statistical tests.

**Welch's T-test**

My initial hypothesis was that I walk less during exam months.

H0: Average daily step counts are equal during exam and regular months.

H1: Average daily step counts are lower during exam months.

I used Welch's t-test because it allows two means to be compared without assuming equal population variances.

| Result | Value |
|---|---|
| Mean difference | -90.55 steps |
| T-statistic | -0.3253 |
| P-value | 0.372533 |

Since the p-value is greater than 0.05, I failed to reject the null hypothesis.

Although my average step count was slightly lower during exam months, the difference was not statistically significant under the test assumptions.

**One-way ANOVA**

I also wanted to investigate whether there was a significant difference between exam months, regular months and summer breaks.

H0: All three population means are equal.

H1: At least one population mean is different.

| Result | Value |
|---|---|
| F-statistic | 3.5133 |
| P-value | 0.030111 |

Since the p-value is below 0.05, I rejected the null hypothesis under the assumptions of classical ANOVA.

However, this test does not tell us which specific groups are different.

**Post-hoc Analysis**

To identify which groups differed, I performed pairwise Welch's t-tests and applied Bonferroni correction to reduce the risk of false positives caused by multiple comparisons.

| Comparison | Adjusted P-value | Result |
|---|---|---|
| Exam vs. Regular | 1.000000 | Not significant |
| Exam vs. Summer | 0.114233 | Not significant |
| Regular vs. Summer | 0.049983 | Significant |

My average daily step count was approximately 962 steps higher during regular months than during summer breaks.

The adjusted p-value is extremely close to 0.05, so this finding should be interpreted carefully.

**Weekly Robustness Check**

Daily step counts on consecutive days may not be completely independent. Therefore, I repeated the main hypothesis test using complete weekly averages instead of individual daily observations.

Only weeks belonging entirely to a single academic period were included.

| Result | Value |
|---|---|
| Exam weeks | 46 |
| Regular weeks | 77 |
| T-statistic | -0.1025 |
| P-value | 0.459301 |

The weekly analysis also failed to reject the null hypothesis. This result is consistent with the original daily analysis.

**Limitations**

There are several limitations to this study:

- The dataset represents only my personal physical activity and cannot be generalized to all university students.
- Exam months are based on approximate periods rather than exact examination dates.
- My iPhone may not record every step when I am not carrying it.
- Apple Watch records were excluded to avoid double counting.
- Consecutive daily and weekly observations may not be statistically independent.
- Seasonal differences, holidays and lifestyle changes may influence the results.
- The assumptions of the statistical tests may not be fully satisfied.
- The summer break finding was not separately validated using weekly averages.

Therefore, the results should be interpreted as associations rather than causal relationships.

**Conclusion**

At the beginning of this project, I expected my physical activity to decrease during exam months. However, the statistical results did not provide sufficient evidence to support this expectation.

Both the daily t-test and the weekly robustness check produced consistent conclusions.

Interestingly, my average daily step count was lower during summer breaks than during regular academic months. One possible explanation is that attending university provides a more structured and physically active daily routine, although further research would be needed to investigate this.

I also observed an increase of approximately 25% in my average daily step count between 2023 and 2026, although the years have different observation coverage.

Overall, this project allowed me to investigate my own daily habits using real personal data and compare my initial expectations with statistical evidence.

**Tools Used**

Python, Pandas, NumPy, Matplotlib, Seaborn, SciPy, Apple Health and GitHub.

**Project Files**

| File | Description |
|---|---|
| daily_steps.csv | Processed daily step count dataset |
| step_counts.py | Data extraction and preprocessing |
| analysis.py | Statistical analysis and visualization |
| PNG files | Graphs generated during the analysis |
| README.md | Project documentation |

**How to Run the Analysis**

Install the required Python libraries:

```bash
pip install pandas numpy matplotlib seaborn scipy
```

Run the analysis script:

```bash
python analysis.py
```

The original Apple Health XML file is not publicly shared because it contains private health information.

Generative AI was used to assist with coding, debugging, statistical interpretation and documentation.
