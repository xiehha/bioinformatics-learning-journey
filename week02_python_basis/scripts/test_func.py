# 要求：根据calculate_mean(data_list)。传入一个列表，返回平均值。如果列表为空，返回 0。
def calculate_mean(data_list):
    if len(data_list) == 0:
        return 0
    return sum(data_list) / len(data_list)

print(calculate_mean([0.1, 0.2, 0.3]))