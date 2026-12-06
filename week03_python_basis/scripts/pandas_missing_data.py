import pandas as pd

file_path = 'data/week03_pandas_growth_curve_data.csv'
df = pd.read_csv(file_path)

print('---1. 找出缺失值的位置---')
print(df[df['od600'].isna()])

print('\n---2. 统计每列缺失值的数量---')
print(df.isna().sum())

print('\n---3. 检查是否有完全重复的行---')
print(f'重复行数量:{df.duplicated().sum()}')

# ------缺失值处理的两种手段------
print('\n---4. 直接删除包含缺失值的行---')
df_dropped = df.dropna()
print(f'删除缺失值后的行数：{len(df_dropped)}')

print('\n---5. 用 0 填补缺失值---')
df_filled = df.fillna(0)
print(df_filled[df_filled['sample_id'] == 'T08_R2'])
