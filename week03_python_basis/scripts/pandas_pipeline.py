import pandas as pd
import os

# 1. 环境准备
if not os.path.exists('results'):
    os.makedirs('results')

input_file = 'data/week03_pandas_growth_curve_data.csv'
output_file = 'results/growth_summary_pandas.csv'

print('>>> 1. 读取数据...')
df = pd.read_csv(input_file)

print(f'>>> 2. 数据初始状态:{df.shape[0]}行，{df.shape[1]}列')
miss_count = df['od600'].isna().sum()
print(f'>>> 3. 发现缺失值： od600 列有{miss_count}个缺失')

print(f'>>> 4. 执行清理：删除含有缺失值的行...')
df_clean = df.dropna(subset=['od600']) # 只针对 od600 列删除缺失，防止误删其他列的有效数据

print(f'>>> 5. 开始按条件分组计算统计量...')
summary = df_clean.groupby(['condition','od600']).agg(
    mean_od600 = ('od600','mean'),
    std_od600 = ('od600','std'),
    valid_count = ('od600','count')
).reset_index()

# 格式化小数点
summary['mean_od600'] = summary['mean_od600'].round(3)
summary['std_od600'] = summary['std_od600'].round(3)

print('>>>6. 导出结果...')
summary.to_csv(output_file,index=False,encoding='utf-8-sig')

print(f'>>> 任务完成！结果已保存至:{output_file}')
