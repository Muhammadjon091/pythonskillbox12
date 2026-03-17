def eng_katta_umumiy_boluvchi():
    a = int(input("a ni kiriting: "))
    b = int(input("b ni kiriting: "))
    umumiy_boluvchi = 1
    for i in range(1, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            umumiy_boluvchi = i
    print(f"Eng katta umumiy bo'luvchi: {umumiy_boluvchi}")

eng_katta_umumiy_boluvchi()