#输入数据：你的 week2_growth_curve_practice_data.csv（24 行数据）。
#计算目标：按 condition（Control/Treatment）和 time_h（0, 2, 4, 6）分组，计算每个组内 3 个重复样本的平均 OD600。
#输出结果：生成一个 growth_summary.csv，最终应只有 8 行数据（2 个条件 × 4 个时间点）。
import csv
input_file = 'data/week2_growth_curve_practice_data.csv'
output_file = 'growth_summary.csv'

# 1.准备一个空字典作为数据桶
data_buckets = {}

print('---正在聚合数据---')
with open(input_file, mode= 'r',newline= '',encoding= 'utf-8-sig' ) as f_in:
    reader = csv.DictReader(f_in)

    for row in reader:
        condition = row['condition']
        time_h = row['time_h']
        od = float(row['od600'])

        # 组合拼接建，例如'control_0'
        group_key = f'{condition}_{time_h}'

        # 如果这个组别还没出现过，就初始化一个空列表
        if group_key not in data_buckets:
            data_buckets[group_key] = []

            #将当前OD值塞进对应的桶里
        data_buckets[group_key].append(od)
print('---正在计算平均值并写入新表---')

with open(output_file,mode= 'w',newline= '',encoding= 'utf-8-sig') as f_out:
    writer = csv.writer(f_out)
    writer.writerow(['condition', 'time_h', 'mean_od600'])

    for group_key,od_list in data_buckets.items():
        parts = group_key.split('_')
        condition = parts[0]
        time_h = parts[1]

        mean_od = sum(od_list) / len(od_list)

        writer.writerow([condition,time_h,f'{mean_od:.3f}'])

    print('汇总完成！已生成 growth_summary.csv')
