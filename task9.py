def main_Menu():
  print("1. Rock paper scissors")
  print("2. Guess the number")
  print("3. Chiqish")
  choice = input("Tanlovingizni kiriting: ")
  if choice == "1":
      rock_paper_scissors()
  elif choice == "2":
      guess_the_number()
  elif choice == "3":
      print("Dasturdan chiqish...")
  else:
      print("Noto'g'ri tanlov, qayta urinib ko'ring.")
      main_Menu()

def rock_paper_scissors():
  import random
  options = ["rock", "paper", "scissors"]
  user_choice = input("Rock, Paper, or Scissors? ").lower()
  computer_choice = random.choice(options)
  print(f"Kompyuter tanladi: {computer_choice}")        
  if user_choice == computer_choice:
      print("Durang!")
  elif (user_choice == "rock" and computer_choice == "scissors") or \
          (user_choice == "paper" and computer_choice == "rock") or \
          (user_choice == "scissors" and computer_choice == "paper"):
      print("Siz yutdingiz!")
  else:
      print("Kompyuter yutdi!")



def guess_the_number():
  import random
  number_to_guess = random.randint(1, 100)
  attempts = 0
  while True:
      user_guess = int(input("1 va 100 orasida son taxmin qiling: "))
      attempts += 1
      if user_guess < number_to_guess:
          print("Juda past!")
      elif user_guess > number_to_guess:
          print("Juda yuqori!")
      else:
          print(f"Tabriklaymiz! Siz {attempts} urinishda sonni topdingiz.")
          break

main_Menu()   