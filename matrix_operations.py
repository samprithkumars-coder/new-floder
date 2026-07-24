# import numpy as np

# mat = [[1,2,3,4],
#        [3,5,6,8],
#        [8,9,3,4]]

# print("Sum of matrix elements is:", np.sum(mat))
# print("Minimum of the matrix is:", np.min(mat))
# print("Maximum of the matrix is:", np.max(mat))
# print("Mean of the matrix is:", np.mean(mat))
# print("Median of the matrix is:", np.median(mat))
# print("Correlation coefficient of the matrix is:\n", np.corrcoef(mat))
# print("Standard deviation of the matrix is:", np.std(mat))

# import numpy as np

# mat = np.array([[1, 7, 3, 4],
#                 [3, 5, 6, 8],
#                 [10, 9, 3, 4]])

# print(mat)

# # Row-wise sum
# print("Sum of array elements row-wise:", np.sum(mat, axis=1))

# # Column-wise sum
# print("Sum of array elements column-wise:", np.sum(mat, axis=0))

# # Row-wise minimum
# print("Minimum of each row:", np.min(mat, axis=1))

import numpy as np

mat = np.array([[1, 7, 3, 4],
                [3, 5, 6, 8],
                [10, 9, 3, 4]])

print(mat)

print("Sum of array elements row-wise:", np.sum(mat, axis=1))
print("Sum of array elements column-wise:", np.sum(mat, axis=0))

print("Row-wise minimum of the matrix:", np.min(mat, axis=1))
print("Column-wise maximum of the matrix:", np.max(mat, axis=0))