load = [10, 50, 20, 80, 30, 90, 40, 60, 10, 20]
smooth_load = []

for i in range(len(load) - 2):
    window = load[i:i+3]
    avg = int(sum(window) / 3)
    smooth_load.append(avg)

print("Исходная нагрузка:", load)
print("Сглаженный тренд:", smooth_load)