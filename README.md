# U.S. Inflation and Unemployment Analysis

## Research Question
Is higher unemployment associated with lower inflation in the United States?

This project examines the relationship between the U.S. unemployment rate and inflation from January 2000 through July 2026 using Python and a simple linear regression.

## Data
The analysis uses monthly U.S. economic data from the Federal Reserve Bank of St. Louis (FRED):

- U.S. Unemployment Rate (UNRATE)
- Consumer Price Index for All Urban Consumers (CPIAUCSL)

The dataset includes one observation for each month.
Because CPI measures the overall price level rather than inflation itself, year-over-year inflation was calculated as the percentage change in CPI compared with 12 months earlier.
Therefore, although the underlying data are monthly, the inflation variable measures the change in prices over the previous year.

## Methodology
The unemployment and CPI datasets were imported using pandas and merged by date.
The date columns were converted to datetime format so that Python could correctly interpret and work with the observations as dates.
Year-over-year inflation was calculated using the 12-month percentage change in CPI:

- inflation = CPI percentage change over 12 months × 100

The analysis was restricted to observations from January 2000 through July 2026.
A scatter plot was created with:

- Unemployment rate on the x-axis
- Year-over-year inflation rate on the y-axis

A simple linear regression was then estimated to measure the relationship between unemployment and inflation.
The regression has the form:

- Inflation = Intercept + Slope × Unemployment

## Results
The regression produced approximately:

- Slope: -0.39
- R-squared: 0.19
- P-value: 3.9 × 10⁻¹⁶

The negative slope indicates that higher unemployment is associated with lower inflation.
More specifically, a 1-percentage-point increase in the unemployment rate is associated with approximately a 0.39-percentage-point decrease in year-over-year inflation.
The R-squared of approximately 0.19 means that about 19% of the variation in inflation in this sample is accounted for by its linear relationship with unemployment.
The very small p-value provides strong statistical evidence that the estimated slope is different from zero.
In general, the results provide evidence of a statistically significant negative relationship between unemployment and inflation in the United States from January 2000 through July 2026.

![Full sample regression](graphs/full_sample.png)

## Robustness Check: Excluding the COVID-19 Period
Because the COVID-19 pandemic caused unusually large changes in both unemployment and inflation, I ran the regression again without the observations from March 2020 through December 2021.
After removing this period, the slope was about -0.385, the R-squared was about 0.175, and the p-value was about 6.1 × 10⁻¹⁴.
These results are very close to the original regression. The slope changed only slightly from about -0.39 to -0.385, which means the negative relationship between unemployment and inflation stayed almost similar even after the COVID period was removed.
The R-squared decreased from about 0.19 to 0.175, so unemployment explains a little less of the variation in inflation without the COVID observations. However, the relationship is still statistically significant.
As a result, this suggests that the negative relationship found in the full sample was not mainly caused by the unusual economic conditions during COVID.

![Full sample regression](graphs/without_covid.png)

## Limitations
This analysis identifies an association between unemployment and inflation, but it does not establish causation.
Inflation is influenced by many factors that are not included in this simple regression, including:

- Monetary policy
- Supply shocks
- Energy prices
- Inflation expectations
- Fiscal policy
- Changes in aggregate demand

The full sample includes the unusual economic conditions of the COVID-19 pandemic. However, the robustness check demonstrates that removing the most active COVID period does not substantially change the estimated relationship.
Additionally, because monthly observations are used, observations close together in time may be related to each other. This simple regression does not account for all of the complexities of economic time-series data.

## Tools Used

- Python
- Pandas
- Matplotlib
- SciPy
- FRED economic data

## Conclusion
The analysis finds a negative and statistically significant relationship between unemployment and inflation from January 2000 through July 2026. The robustness check removing the COVID-19 period demonstrated very similar results, suggesting that the estimated negative relationship was not mainly caused by the pandemic period. However, unemployment alone explains only part of the movement in inflation, and the results should be interpreted as an association rather than a causal relationship.
