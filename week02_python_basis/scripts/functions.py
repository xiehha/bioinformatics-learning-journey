# 1.定义计算平均值的函数
def calculate_mean(data_list):
    if(len(data_list) == 0):
        return 0
    total = sum(data_list)
    mean = total / len(data_list)
    return mean


# 2.定义计算稀释校正OD的函数
def calculate_corrected_od(raw_od,dilution_factor):
    corrected = raw_od * dilution_factor
    return corrected

#---测试函数---
# 测试1：算平均值
my_ods = [0.1, 0.2, 0.3]
avg_result = calculate_mean(my_ods)
print(f'测试1--平均值是{avg_result}')

# 测试2：算稀释校正
sample_od = 0.5
factor = 10
final_od = calculate_corrected_od(sample_od,factor)
print(f'测试2--校正后的OD是{final_od}')

# 测试3：函数可以重复调用
my_ods_2 = [0.05, 0.05, 0.05]
print(f'测试3--新数据的平均值是{calculate_mean(my_ods_2)}')

# 作业：写一个计算稀释倍数的函数
def calculate_dilution_factor(total_concentration,desired_concentration):
    if desired_concentration == 0:
        print('目标浓度不能为0')
    dilution_factor = total_concentration / desired_concentration
    return dilution_factor

total_con = 10
desired_con =0.5
print(f'稀释倍数为{calculate_dilution_factor(total_con,desired_con)}')
