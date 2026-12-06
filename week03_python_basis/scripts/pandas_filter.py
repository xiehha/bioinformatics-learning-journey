import pandas as pd

file_path = 'data/week03_pandas_growth_curve_data.csv'
df = pd.read_csv(file_path)

print('---1. 只提取 sample_id 和 od600 两列---')
# 注意这里是两层方括号
subset_columns = df[['sample_id','od600']]
print(subset_columns.head())

print('\n---2. 筛选出 Treament 组的所有数据---')
treatment_data = df[df['condition'] == 'Treatment']
print(treatment_data.head)

print('\n---3. 多条件筛选（Treatment 组且 4 小时及之后的数据）---')
# 注意：用 & 连接，且每个条件必须用圆括号括起来！
filtered_data = df[(df['condition'] == 'Treatment') & (df['time_h'] >= 4)]
print(filtered_data.head(10))
print(f'平均值是：{filtered_data["od600"].mean():.3f}')



print('\n---4. 使用 loc 一次性提取符合条件的特定列')
# df.loc[行条件, 列列表]
# 找出所有 Control 组，只要样本名和 OD600
control_subset = df.loc[df['condition'] == 'Control',['sample_id','od600']]
print(control_subset.head())
