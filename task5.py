def matn_hisoblagich():
    matn = input("Matn kiriting: ")
    son = input("Qaysi sonni qidiryapmiz? ")
    harf = input("Qaysi harfni qidiryapmiz? ")
    count_son = 0
    count_harf = 0
    for belgi in matn:
        if belgi == son:
            count_son += 1
        if belgi == harf:
            count_harf += 1
    print(f"Matnda {son} soni {count_son} marta va {harf} harfi {count_harf} marta uchraydi.")

matn_hisoblagich()