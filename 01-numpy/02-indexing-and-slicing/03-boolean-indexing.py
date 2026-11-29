import numpy as np

data = np.array(
    [
        [12, 45, 67, 23, 89],
        [34, 78, 21, 56, 90],
        [11, 65, 88, 42, 31],
        [99, 24, 53, 76, 18],
        [43, 87, 29, 61, 72],
        [55, 13, 94, 38, 47],
    ]
)

# Phần 1 — Complex Boolean Conditions
# Lọc tất cả phần tử nằm trong khoảng 25–85, không bao gồm 25 và 85.
result = data[(data > 25) & (data < 85)]
print(result)


# Lọc phần tử chia hết cho 3 nhưng không chia hết cho 2.
b2 = data[(data % 3 == 0) & (data % 2 != 0)]
print(b2)


# Lọc phần tử nhỏ hơn 20 hoặc lớn hơn 80, sau đó sắp xếp tăng dần.
b3 = data[(data < 20) | (data > 80)]
sorted = np.sort(b3)
print("b3", sorted)

# Lọc phần tử lớn hơn 30, nhỏ hơn 90 và chia hết cho 5.
b4 = data[(data > 30) & (data < 90) & (data % 5 == 0)]
print("b4", b4)


# Lọc phần tử không nằm trong khoảng 40–70.
b5 = data[(data < 40) | (data > 70)]
print("b5", b5)

# Lọc phần tử thỏa mãn ít nhất một trong ba điều kiện: nhỏ hơn 20, lớn hơn 90, chia hết cho 7.
b6 = data[(data < 20) | (data > 90) | (data % 7 == 0)]
print("b6", b6)

# Part 2 — Row & Column Boolean Filtering
# First get all the row in the columns with index equal 1 greater than 50
b7 = data[data[:,1] > 50]
print("b7", b7)

#Get all the rows have at least one element greater than 90 
#To solve this problem, we will use np.any with axis equal 1
b8 = data[(data > 90).any(axis=1)]
print("b8", b8)

#Get all rows that all elements are greater than 10
b9 = data[(data > 10).all(axis=1)]
print("b9", b9)

#Get all rows that have at least 3 elements greater than 50
b10 = data[(data > 50).sum(axis=1) >= 3]