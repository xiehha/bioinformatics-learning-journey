import pandas as pd

print('---1. 读取 CSV 文件---')
file_path = 'data/week03_pandas_growth_curve_data.csv'
df = pd.read_csv(file_path)

print('\n---2. 预览前 5 行（head）---')
print(df.head())

print('\n---3. 查看数据总体概括（info）---')
# 这是极其重要的一步！它会显示行数、列数、每列的数据类型、以及非空值的数量
df.info()

print('\n4. 查看数值列的统计量(describe)---')
# 这会自动算出 od600 等数值列的平均值、标准差、最小最大值等
print(df.describe())

print('\n---5. 查看列的数据类型(dtypes)---')
print(df.dtypes)

print('\n---6. 查看行列数(shape)---')
print(f'数据的形状是: {df.shape}')
