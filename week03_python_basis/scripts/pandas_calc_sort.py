import pandas as pd

file_path = 'data/week03_pandas_growth_curve_data.csv'
df = pd.read_csv(file_path)

print('---1. 新增列：数据质量标记---')
# 新增一列，如果OD600缺失，标记为‘异常’，否则标记为‘正常’
# np.where 是Pandas里非常常用的条件赋值写法
df['quality_status'] = df['od600'].isna().map({True:'缺失',False:'正常'})
print(df.head())

print('---2. 排序(sort_values)---')
# 按OD600从大到小排序（降序 ascending=False)
# na_position='last'表示把缺失值排到最后
df_sorted = df.sort_values(by = 'od600', ascending = False, na_position='last')
print(df_sorted[['sample_id','condition','od600']].head(5))

print('---3. 频数统计(value_counts)---')
# 统计 Control 和 Treament 各有多少个样本
print('各条件样本数：\n',df['condition'].value_counts())

print('---4. 统计极值与均值---')
print(f"最大 OD600：{df['od600'].max()}")
print(f"最小OD600：{df['od600'].min()}")
print(f"总体平均OD600：{df['od600'].mean():.4f}")
