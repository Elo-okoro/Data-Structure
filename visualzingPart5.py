import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# usa_housing = pd.read_csv("USA_Housing.csv")
# print(usa_housing.head())
# print(usa_housing.tail())
# sns.pairplot(usa_housing.head())
# plt.show()


usa_housing = pd.read_csv("USA_Housing.csv")
print(usa_housing.tail())
sns.scatterplot(usa_housing.tail())
plt.grid(True)
plt.show()

# sns.FacetGrid 
# #structured 
# sns.JointGrid
# sns.PairGrid
