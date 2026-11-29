import pandas as pd

# Read data by pandas
data = pd.read_csv("05-projects/data/student_performance.csv")

print("=" * 50)
print("1. TỔNG QUAN DỮ LIỆU (OVERVIEW)")
print("=" * 50)
print(f"Kích thước dữ liệu   : {data.shape[0]} dòng, {data.shape[1]} cột")
print(f"Số dòng bị trùng lặp : {data.duplicated().sum()}")
print("\nSố lượng giá trị bị khuyết (Missing values):")
print(data.isnull().sum())

print("\n" + "=" * 50)
print("2. XEM TRƯỚC DỮ LIỆU (PREVIEW)")
print("=" * 50)
print("--- 5 dòng đầu tiên (Head) ---")
print(data.head())
print("\n--- 5 dòng cuối cùng (Tail) ---")
print(data.tail())

print("\n" + "=" * 50)
print("3. KIỂU DỮ LIỆU CÁC CỘT (DATA TYPES)")
print("=" * 50)
print(data.dtypes)

print("\n" + "=" * 50)
print("4. THỐNG KÊ MÔ TẢ (STATISTICAL SUMMARY)")
print("=" * 50)
print(data.describe())
print("=" * 50)
