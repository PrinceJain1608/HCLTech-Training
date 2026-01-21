# Question 1: Line Plot – Mean Sepal Length
# Question
# Using iris.csv:
# Calculate the average sepal length of all flowers.
# Plot a line graph of the first 20 sepal length values.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/iris.csv")
mean_sepal_length = df["sepal_length"].mean()
print("Average Sepal Length:", mean_sepal_length)
a = df["sepal_length"].head(20)
plt.plot(a)
plt.show()

# Question 2: Scatter Plot – Relationship Analysis
# Question
# Using the Iris dataset:
# How many flowers have petal length greater than 5 cm?
# Plot a scatter plot between sepal_length and petal_length.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/iris.csv")
count = df[df["petal_length"] > 5].shape[0]
print("Count", count)
plt.scatter(df["sepal_length"], df["petal_length"])
plt.show()

#Question 3: Bar Chart – Species Count
# Question
# Using iris.csv:
# Find the number of flowers of each species.
# Represent the result using a bar chart.
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("data/iris.csv")
species_count = df["species"].value_counts()
print(species_count)
plt.bar(species_count.index, species_count.values)
plt.show()

#Question 4: Pie Chart – Species Distribution Percentage
# Question
# Using Iris data:
# Calculate the percentage distribution of each species.
# Plot a pie chart to represent it.
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("iris.csv")

percentage = df["species"].value_counts(normalize=True) * 100
print(percentage)

plt.pie(
    percentage,
    labels=percentage.index,
    autopct='%1.1f%%',
    startangle=90
)
plt.title("Iris Species Distribution")
plt.show()

#Question 5: Scatter Plot – Size & Color Mapping
# Question

# Using Iris dataset:
# Identify the flower with the maximum petal width.
# Create a scatter plot where:
# X-axis → sepal_length
# Y-axis → sepal_width
# Color → petal_length
# Size → petal_width

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/iris.csv")

max_row = df.loc[df["petal_width"].idxmax()]
print("Flower with maximum petal width:")
print(max_row)

plt.scatter(
    df["sepal_length"],
    df["sepal_width"],
    c=df["petal_length"],
    s=df["petal_width"] * 50,
    cmap="viridis",
    alpha=0.6
)

plt.colorbar(label="Petal Length")
plt.xlabel("Sepal Length")
plt.ylabel("Sepal Width")
plt.title("Iris Dataset Multidimensional Scatter Plot")
plt.show()