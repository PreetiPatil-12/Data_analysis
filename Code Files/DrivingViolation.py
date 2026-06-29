import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
data=pd.read_csv("d:\\Indian_Traffic_Violations.csv")
df=data[['Violation_ID','Violation_Type','Location','Vehicle_Type']]
df.columns=['V_ID','Violation','Loc','Vehicle']
#today=df[df.D_Date=="2022-05-17"]
#print(today.head())
#maxdt=today.sort_values(by='D_Date',ascending=False)
#print(maxdt)
sns.countplot(x='Loc',hue='Violation',data=df)
plt.show()