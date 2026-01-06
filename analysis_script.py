import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import statsmodels.api as sm


# 1. GENERATE SYNTHETIC HEALTH DATA
np.random.seed(42)
data = pd.DataFrame({
   'Health_Center_ID': range(1, 1001),
   'AI_Adoption': np.random.choice([0, 1], size=1000), # 1 = AI used, 0 = No AI
   'Staff_Count': np.random.randint(5, 50, size=1000),
   'Daily_Patients': np.random.randint(100, 500, size=1000)
})


# Create 'Wait_Time' where AI adoption reduces wait time by ~15 mins
data['Wait_Time'] = (80 - (data['AI_Adoption'] * 15) - (data['Staff_Count'] * 0.5) + np.random.normal(0, 5, 1000))


# 2. DATA ANALYSIS (Efficiency Check)
print("Average Wait Time by AI Adoption:")
print(data.groupby('AI_Adoption')['Wait_Time'].mean())


# 3. STATISTICAL MODELING (Causal Inference)
# Goal: Is the reduction in wait time statistically significant?
X = data[['AI_Adoption', 'Staff_Count']]
X = sm.add_constant(X) # Add an intercept
y = data['Wait_Time']


model = sm.OLS(y, X).fit()
print(model.summary()) # This is what you show to prove your research is valid


# 4. VISUALIZATION
plt.figure(figsize=(10, 6))
sns.boxplot(x='AI_Adoption', y='Wait_Time', data=data, palette='Set2')
plt.title('Impact of AI Adoption on Patient Wait Times (Simulated)')
plt.xlabel('AI Adoption (0 = No, 1 = Yes)')
plt.ylabel('Wait Time (Minutes)')
plt.show()


# 1. ADD INTERNET RELIABILITY (0 = Poor/2G, 1 = Great/5G)
data['Internet_Reliability'] = np.random.choice([0, 1], size=1000)


# 2. CREATE THE INTERACTION TERM
# This variable asks: "What is the combined effect of having AI AND good Internet?"
data['AI_x_Internet'] = data['AI_Adoption'] * data['Internet_Reliability']


# 3. RUN THE INTERACTION REGRESSION
X_inter = data[['AI_Adoption', 'Internet_Reliability', 'AI_x_Internet', 'Staff_Count']]
X_inter = sm.add_constant(X_inter)
y = data['Wait_Time']


model_inter = sm.OLS(y, X_inter).fit()
print(model_inter.summary())





