import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
data=pd.read_csv("d:\\Latest Covid-19 India Status.csv")
df=data[['State/UTs','Total Cases','Active']]
df.columns=['St','T cases','Act']
#statewise=df[df.St=='Karnataka']
#print(statewise)
#sorted=df.sort_values(by='T cases')
#print(sorted)
sns.barplot(x='St',y='T cases',data=df)
plt.show()

