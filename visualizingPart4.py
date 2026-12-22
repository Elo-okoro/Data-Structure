import matplotlib.pyplot as plt
bloodsugar_men = [100, 75, 199, 220, 78, 90, 67, 89, 92, 71]
bloodsugar_women = [200, 65, 185, 98, 55, 89, 90, 56, 78, 83]
type = [bloodsugar_men, bloodsugar_women]
colors = ['magenta', 'blue']
labels = ['Male Blood Sugar', 'Female Blood Sugar']
bins = [50, 100, 150, 200, 225]
plt.hist(type, color=colors, bins=bins, label=labels, orientation='horizontal')
plt.xlabel("Blood Sugar For Men")
plt.ylabel("Blood Sugar For Women")
plt.title("Blood Sugar In Both Genders")
plt.legend()
plt.show()
