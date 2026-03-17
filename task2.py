def test():
  son = int(input("Butun sonni kiriting: "))

  if son > 0:
      positive()
  elif son < 0:
      negative()
  else:
      print("Nol")
      input("Yana raqam kiritish uchun 'Enter'ni bosing.")
      test()


def positive():
  print("Musbat")
  input("Yana raqam kiritish uchun 'Enter'ni bosing.")
  test()


def negative():
  print("Manfiy")
  input("Yana raqam kiritish uchun 'Enter'ni bosing.")
  test()


test()