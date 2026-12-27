import matplotlib.pyplot as plt
import pandas as pd 
import seaborn as sns

heart = pd.read_csv("heart.csv")
heart.head(10)
sns.scatterplot(data = heart, x = "sex", y = "oldpeak", hue = "target")
sex_1 = heart.loc[heart['sex'] == 1]
age_50 = heart.loc[heart['age']>= 50]
count = [len(sex_1), (len(age_50))]
plt.bar(["male", "age 50 or above"], count, color = "green")
plt.title("Records On Males 50 and above")
plt.grid(True)
plt.ylabel("Male")
plt.xlabel("50")
plt.legend()
bins = [50, 100, 150]
colors = ["pink"]
plt.hist(heart["age"], color=colors,bins=bins, orientation="horizontal", edgecolor = "black")
plt.legend()
plt.show()
