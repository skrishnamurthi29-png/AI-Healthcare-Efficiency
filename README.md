# AI-Healthcare-Efficiency
Multiple Regression - AI and Health Correlation
AI Labour-Equivalence in Primary Healthcare Systems
An Econometric Analysis of Operational ROI and Infrastructure Resilience
🏥 Overview
This project provides a quantitative framework for measuring the Return on Investment (ROI) of Artificial Intelligence in resource-constrained clinical settings. By modelling the relationship between AI adoption, staff count, and patient wait times, we identify the "force multiplier" effect of technology in mitigating global healthcare labour shortages.
Key Findings
Labour Substitution: AI adoption correlates with a 15.2-minute reduction in patient wait times ($p < 0.001$).
Staffing Equivalence: One AI integration delivers efficiency gains equivalent to adding approximately 30.5 additional staff members per facility.Infrastructure Robustness: The interaction between AI efficiency and internet reliability was found to be statistically non-significant ($p = 0.370$), suggesting that "Edge-AI" solutions are viable regardless of the digital divide.
Methodology
The analysis utilises Ordinary Least Squares (OLS) Regression with interaction terms to isolate the impact of technology from infrastructure variables.$$Wait\_Time = \beta_0 + \beta_1(AI) + \beta_2(Staff) + \beta_3(AI \times Internet) + \epsilon$$
