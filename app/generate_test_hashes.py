from passwords import hash_password

for i in range(1,21):
    hashed = hash_password("GymTest2026!")

    print(f"SET @hash{i} = '{hashed}';")