import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")
print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print(df.isnull().sum())
sns.countplot(x='Department', hue='Attrition', data=df)
plt.show()

df.to_csv("clean_hr_data.csv", index=False)
print("Cleaned data saved")