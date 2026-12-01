od_values = [0.05,0.15,0.25,0.35,0.45]

total_od = 0
high_od_count = 0

for od in od_values:

    total_od = total_od + od

    if od > 0.2:
        high_od_count = high_od_count + 1

print(f'OD600总和为:{total_od}')
print(f'OD600大于0.2的数量为：{high_od_count}')

average_od = total_od / len(od_values)
print(f'OD600平均值为:{average_od:.3f}') #.3f 意思是保留3位小数
