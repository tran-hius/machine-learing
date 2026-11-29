import matplotlib.pyplot as plt
import numpy as np


categories = ["Grains", "Fruit", "Vegetables", "Protein", "Dairy", "Sweets"]
values = np.array([4,3,2,5,3,1])

plt.barh(categories, values, color="skyblue")
plt.title("Daily Consumption")
plt.xlabel("Food")
plt.ylabel("Quantity")
plt.show()