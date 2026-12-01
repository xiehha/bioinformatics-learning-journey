import csv

# 1. 定义输入和输出文件的路径
input_file = 'data/week2_growth_curve_practice_data.csv'
output_file = 'results.csv' # 放在项目根目录下

print('---开始读数据---')

# 2. 读取CSV
with open (input_file, mode='r', newline='',encoding='utf-8-sig') as f:
    reader = csv.DictReader(f)

    # 用for循环逐行读数
    for row in reader:
        sample_id = row['sample_id']
        od600 = float(row['od600'])

        print(f'样本{sample_id}的OD600是{od600}')

# 3. 写入CSV（新数据写入）
# 写 CSV 的时候，带上 encoding='utf-8-sig' 永远不会错。
with open(output_file, mode= 'w', newline='', encoding= 'utf-8-sig') as f:
    writer = csv.writer(f)

    #写入表头
    writer.writerow(['sample_id', 'od600'])

    #写入数据
    writer.writerow(['C_0_R1', 0.08])
    writer.writerow(['C_0_R2', 0.09])
    writer.writerow(['C_0_R3', 0.08])

print(f'数据已成功写入{output_file}')

# 作业：
#1.读取input_file.
#2.创建一个新的CSV,叫 high_od_samples.csv。
#3.只挑出0D600>0.2的样本。
#4.把这些样本的 sample_id 和 od600 写入新文件。

input_file_2 = 'data/week2_growth_curve_practice_data.csv'
output_file_2 = 'results_high_od_samples.csv'

with open(input_file_2, mode='r', newline='', encoding='utf-8-sig') as f_in:
    reader = csv.DictReader(f_in)
    with open(output_file_2, mode='w', newline='', encoding='utf-8-sig') as f_out:
        writer = csv.writer(f_out)
        writer.writerow(['sample_id','od600'])

        for row in reader:
            if float(row['od600']) > 0.2:
                writer.writerow([row['sample_id'], float(row['od600'])])

print(f'数据已成功写入{output_file_2}')
    