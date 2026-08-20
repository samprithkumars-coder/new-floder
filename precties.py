# import numpy as np
# a = [1,2,3,4]
# sum = np.sum(a)

# min = np.min(a)

# max = np.max(a)

# mean  = np.mean(a)

# med = np.median(a)

# cor = np.corrcoef(a)

# std = np.std(a)


# print(sum,
# min,max,
# mean,med,
# cor,std)



import numpy as np
import matplotlib as plt

mat = [[1, 2, 3, 4],
    [3, 5, 6, 8],
    [8, 9, 3, 4]]

total = np.sum(mat)
print("Sum of matrix elements is:", total)

minimum = np.min(mat)
print("Minimum of the matrix:", minimum)

maximum = np.max(mat)
print("Maximum of the matrix:", maximum)

mean = np.mean(mat)
print("Mean of the matrix:", mean)

median = np.median(mat)
print("Median of the matrix:", median)

cor = np.corrcoef(mat)
print("Correlation coefficients of the matrix elements:\n", cor)

std = np.std(mat)
print("Standard deviation of matrix elements is:", std)
