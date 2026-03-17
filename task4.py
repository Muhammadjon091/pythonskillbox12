def teskari(son):
  teskari_son = son[::-1]
  print("Teskari raqam:", teskari_son)

while True:
  son = input("Raqamni kiriting: ")

  if son == "0":
      print("Dastur yakunlandi!")
      break

  teskari(son)