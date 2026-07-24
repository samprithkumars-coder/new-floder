# import pandas as pd
# import matplotlib.pyplot as plt

# iris = pd.read_csv("iris.csv", header=None)

# plt.scatter(iris[0], iris[1])

# plt.title("Iris Dataset")
# plt.xlabel("Sepal Length")
# plt.ylabel("Sepal Width")




# import pandas as pd
# import matplotlib.pyplot as plt

# # Read CSV
# iris = pd.read_csv("iris.csv", header=None)

# # Colors
# colors = {
#     "Iris-setosa": "red",
#     "Iris-versicolor": "green",
#     "Iris-virginica": "blue"
# }

# # Plot one point at a time
# for i in range(len(iris)):
#     plt.scatter(
#         iris.iloc[i, 0],   # sepal length
#         iris.iloc[i, 1],   # sepal width
#         c=colors[iris.iloc[i, 4]]
#     )

# plt.title("Iris Dataset")
# plt.xlabel("Sepal Length")
# plt.ylabel("Sepal Width")
# plt.show()

# import pandas as pd
# import matplotlib.pyplot as plt

# # Read CSV
# iris = pd.read_csv("iris.csv", header=None)

# # Plot all four numeric columns
# plt.plot(iris[0], label="Sepal Length")
# plt.plot(iris[1], label="Sepal Width")
# plt.plot(iris[2], label="Petal Length")
# plt.plot(iris[3], label="Petal Width")

# # Title and legend
# plt.title("Iris Dataset")
# plt.legend()

# plt.show()



# import pandas as pd

# wine_reviews = pd.read_csv("winemag-data-130k-v2.csv")

# print(wine_reviews.head())


import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
wine_reviews = pd.read_csv("winemag-data-130k-v2.csv")

# Create histogram
plt.hist(wine_reviews["points"])

# Title and labels
plt.title("Wine Review Scores")
plt.xlabel("Points")
plt.ylabel("Frequency")

# Show graph
plt.show()

