#Numpy_Practice

#1. Create an Array
# Import the NumPy library.
# Create a 1D array containing numbers from 1 to 10.
# Print the array.
import numpy as np
a = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
a

#2. Create a 2D Array
#- Create a 3×3 array containing numbers from 1 to 9.
#- Display the array.
b = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
b

#3. Array Properties
#- Create a 3×4 array.
#- Find its:
#  - Shape
#  - Dimensions
#  - Size
#  - Data type
arr = np.array([[1, 2, 3, 4],
                [5, 6, 7, 8],
                [2, 3, 5, 6]])
print(f'The shape of the array: {arr.shape}');
print(f'The dimension of the array: {arr.ndim}');
print(f'The size of the array: {arr.itemsize}');
print(f'The data type of array: {arr.dtype}');

#4. Array of Zeros and Ones
#- Create a 3×3 array filled with zeros.
#- Create a 2×4 array filled with ones.
zeros = np.zeros([3, 3]);
ones = np.ones([3, 3]);
print(zeros)
print(ones);

#5. Array using arange()
#- Generate numbers from 10 to 50 with a step size of 5.
steps = np.linspace(10, 50, 5);
steps

#6. Array using linspace()
#- Generate 10 equally spaced numbers between 0 and 100.
nums = np.linspace(10, 100, 10);
nums

#7. Array Indexing
#- Create an array [10, 20, 30, 40, 50].
#- Access the first, third, and last elements.
arr = np.array([10, 20, 30, 40, 50]);
print(arr[0]);
print(arr[2]);
print(arr[4]);

#8- Create an array containing numbers from 1 to 20.
#- Extract:
#  - First five elements.
#  - Last five elements.
#  - Elements from index 5 to 14.
array = ny.array([1 ,2 ,3 ,4 ,5 ,6 ,7 ,8 ,9 ,10 ,11 ,12 ,13 ,14 ,15 ,16 ,17 ,18, 19 ,20 ]);
print(array[:5:1]);
print(array[15:20:1]);
print(array[5:14:1]);


#9. Array Reshaping
#- Create an array containing numbers from 1 to 12.
#- Reshape it into a 3×4 matrix.
num = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]);
print(num.reshape(3, 4));

#10. Array Flattening
#- Create a 3×3 matrix.
#- Convert it into a 1D array.
num = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]]);
flatten_array = num.flatten();
print(flatten_array);
