import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
data=pd.read_csv("d:\\india_cancer_patients_2022_2025.csv")
df=data[['Patient_ID','Age','Diagnosis_Date','Status']]
df.columns=['P_ID','Age','D_Date','Status']
today=df[df.D_Date=="2022-05-17"]
#print(today.head())
maxdt=today.sort_values(by='D_Date',ascending=False)
#print(maxdt)
sns.barplot(x='Stage',y='Age',hue='Status',data=data)
plt.show()