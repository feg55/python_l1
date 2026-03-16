db1 = [101, 102, 105, 108, 110]
db2 = [105, 199, 101, 115, 105]
eq_users = []

for user in db1:
    if user in db2 and user not in eq_users:
        eq_users.append(user)

print("Совпадающие ID:", eq_users)