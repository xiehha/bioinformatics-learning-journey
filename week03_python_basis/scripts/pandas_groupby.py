import pandas as pd
import os

# 确保 results 文件夹存在
if not os.path.exists('results'):
    os.makedirs('results')

# 1. 读取数据
file_path = 'data/week03_pandas_growth_curve_data.csv'
df = pd.read_csv(file_path)

print('---1. 开始分组聚合(groupby & agg)---')
# 按 condition 和 time_h 分组，对 od600 算平均值、标准差、有效个数
summary = df.groupby(['condition','time_h']).agg(
    mean_od600=('od600','mean'),
    std_od600=('od600','std'),
    valid_count=('od600','count')
).reset_index() # 把原来的索引变回列

# 把平均值保留3位小数，方便看
summary['mean_od600'] = summary['mean_od600'].round(3)
summary['std_od600'] = summary['std_od600'].round(3)

print(summary)

print('\n2. 导出为CSV---')
output_file = 'results/growth_summary_pandas.csv'
summary.to_csv(output_file,index=False,encoding='utf-8-sig')
print(f'汇总表已经保存到：{output_file}')