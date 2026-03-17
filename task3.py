def raqamlar_amallari():
    son = input("Son kiriting: ")
    print("Amalni tanlang:")
    print("1 - Raqamlar yig'indisi")
    print("2 - Maksimal raqam")
    print("3 - Minimal raqam")    
    amal = input("Tanlovingiz (1/2/3): ")
    raqamlar = [int(r) for r in son]

    if amal == "1":
        natija = sum(raqamlar)
        print("Raqamlar yig'indisi:", natija)

    elif amal == "2":
        natija = max(raqamlar)
        print("Maksimal raqam:", natija)

    elif amal == "3":
        natija = min(raqamlar)
        print("Minimal raqam:", natija)

    else:
        print("Noto'g'ri tanlov!")


raqamlar_amallari()