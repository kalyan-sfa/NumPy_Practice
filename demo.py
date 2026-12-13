#Intermediate level exercice for NumPy
#11. Create two arrays
    #A = [10, 20, 30, 40]
    #B = [1, 2, 3, 4]
#Perform addition, subtraction, multiplication, and division operations.

import numpy as np
A = np.array([10, 20, 30, 40]);
B = np.array([1, 2,3 , 4]);
print(f'Addition: {A + B}');
print(f'Subtraction: {A - B}');
print(f'Multiplication: {A * B}');
print(f'Division: {A / B}');

#12. Statistical Operations
#Create an array containing [12, 25, 35, 45, 55]
#Calculate: Sum, Mean, Median, Minimum, Maximum, Standard Deviation, Variance
C = np.array([12, 25, 35, 45, 55]);
print(f'Sum: {np.sum(C)}');
print(f'Mean: {np.mean(C)}');
print(f'Median: {np.median(C)}');
print(f'Minimum: {np.min(C)}');
print(f'Maximum: {np.max(C)}');
print(f'Standard Deviation: {np.std(C)}');
print(f'Variance: {np.var(C)}');

#13. Find Even and odd numbers between 1 and 50
A = np.arange(1, 51, 1);
even_numbers = A[A % 2 == 0];
Odd_Numbers = A[A % 2 != 0];
print(f'Even numbers: {even_numbers}');
print(f'Odd_Numbers:{Odd_Numbers}');

#14. Boolean Filtering
Bool = np.array([15, 30, 45, 60, 75, 90]);
print(f'Boolean Filtering greater than 40: {Bool[Bool > 40]}');
print(f'Boolean Filtering between 30 and 80: {Bool[(Bool > 30) & (Bool < 80)]}');

#15. Replace array elements
arr = np.array([10, 20, 30, 40, 50]);
arr[arr > 25] = 100;
print(f'Array after replacing elements less than 25 with 100: {arr}');

#16. Sorting an array
nums = np.array([45, 12, 78, 23, 9, 56]);
ascending_order = np.sort(nums);
descending_order = np.sort(nums)[::-1];
print(f'Ascending order: {ascending_order}');
print(f'Descending order: {descending_order}');

#17. 
import numpy as np

arr = np.array([10, 20, 10, 30, 20, 40, 50, 30])

unique_elements = np.unique(arr)
occurence = np.unique(arr, return_counts=True)

print(unique_elements)

for item in zip(unique_elements, occurence[1]):
    print(f"Element: {item[0]}, Occurrence: {item[1]}");

#18
A = np.array([1, 2, 3])
B = np.array([4, 5, 6])
horizontal_stack = np.hstack([A, B]);
print(f'Horizontal stack: {horizontal_stack}');
vertical_stack = np.vstack([A, B]);
print(f'Vertical_satck: {vertical_stack}');

#19
A = np.array([[1, 2],
              [3, 4]]);

B = np.array([[5, 6],
              [7, 8]]);

Add = np.add(A, B);
Sub = np.subtract(A, B);
Mul = np.dot(A, B);
A_Trans = A.T;
B_Trans = B.T
print(Add);
print(Sub);
print(Mul);
print(A_Trans);
print(B_Trans);

#Advanced level exercice for NumPy
#20
nums = np.random.randint(10, 100, 10);
print(nums);
print(f'Largest number: {np.max(nums)}');
print(f'Lowest element: {np.min(nums)}');
print(f'Average: {np.mean(nums)}');

#21
arr = np.array([10, 50, 20, 80, 40, 90]);
second_largest = np.max(arr[arr != np.max(arr)]);
print(second_largest);

#22
arr = np.array([10, 20, np.nan, 40, np.nan, 60])
missing_values = np.isnan(arr);
print(f'Missing values: {missing_values}');
sum = np.sum(missing_values);
print(f'Sum of missing values: {sum}');
mean = np.nanmean(arr);
print(f'Mean values: {mean}');
arr[np.isnan(arr)] = mean;
print(arr);

#23
A = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])

B = np.array([[9, 8, 7],
              [6, 5, 4],
              [3, 2, 1]])

mul = np.dot(A, B);
print(mul);
sum = np.sum(mul);
print(sum);

#24
arr = np.array([[1,  2,  3,  4],
                [5,  6,  7,  8],
                [9, 10, 11, 12],
                [13, 14, 15, 16]]);

diag = np.diag(arr);
print(diag);
sum = np.sum(diag);
print(sum);

#25
arr = np.array([[10, 20, 30],
                [40, 50, 60],
                [70, 80, 90]]);
col_sum = np.sum(arr, axis=0);
print(f'Column-wise sum: {col_sum}');
row_sum = np.sum(arr, axis=1);
print(f'Row-wise sum: {row_sum}');

#26
A = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]]);

B = np.array([10, 20, 30]);
matrix_sum = np.add(A, B);
print(matrix_sum);

#27
arr = np.array([10, 20, 30, 40, 50]);
min = np.min(arr);
max = np.max(arr);
normalized_arr = (arr - min)/(max - min);
print(normalized_arr);

#28
arr = np.array([10, 20, 30, 40, 50]);
mean = np.mean(arr);
varience = np.var(arr);
Standard_deviation = np.std(arr);
print(f'Mean: {mean}');
print(f'Varience: {varience}');
print(f'Standard deviation: {Standard_deviation}');

#29
arr = np.array([45, 12, 78, 34, 89, 23, 5]);
max_index = np.argmax(arr);
min_index = np.argmin(arr);
print(f'Max index: {max_index}');
print(f'Min index: {min_index}');

#30
arr = np.array([45, 12, 78, 34, 89, 23, 5]);
asce_order = np.sort(arr);
desc_order = np.sort(arr)[::-1];
print(asce_order);
print(desc_order);
print(arr);