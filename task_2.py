score_arr = []

for week in range(1, 17):
    if week % 4 == 0:
        score_arr.append("Контроль")
    else:
        score_arr.append(4)

print("Учебный план на семестр:")
print(score_arr)