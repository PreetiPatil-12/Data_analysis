import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
data=pd.read_csv("d:\\India LPG crisis.csv")
df=data[['Month','State','Avg_Supply_Gap']]
df.columns=['Month','state','gap']
#maxdt=df.sort_values(by='Dt',ascending=False)
#print(maxdt)
sns.lineplot(
    x='Month',
    y='gap',
    hue='state',
    data=df,
    marker='o',
    linewidth=2.5
)
plt.show()