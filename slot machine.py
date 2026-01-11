import random
shapes= "🍉🍋🍇⭐🔔🍎"

def spin():
  shapelist = list(shapes)
  result= []

  for shape in range(3):
    result.append(random.choice(shapelist))

  return result

def display(res):
  dis = " | ".join(res)
  return dis

def winloss(res,bet):
  if res[0] == res[1] == res[2]:   #win condition
    if res[0] == "🍉":
      return bet*2
    elif   res[0] == "🍋":
      return bet*3
    elif   res[0] == "🍇":
      return bet*4
    elif   res[0] == "⭐":
      return bet*5
    elif   res[0] == "🔔":
      return bet*10
    elif   res[0] == "🍎":
      return bet*20
  else:                             #lose condition
    return 0

def main():
  print("Welcome to the slot machine..")
  print("-----------------------------")
  newshape = " ".join(shapes)
  print(f"Shapes are: {newshape}")
  print("-----------------------------")

  balance = 100

  while balance>0:
    print(f"Your balance is: ${balance}")
    try:
      bet = int(input("Enter you bet in $: "))

    except ValueError:
      print("Invalid bet.")
      continue

    if bet<=0:
      print("Invalid bet.")
      continue
    elif bet>balance:
      print("Your bet cant be more than your balance.")
      continue
    print("-----------------------------")
    balance-=bet
    res = spin()
    print("Spinning.....")
    res1=display(res)
    print("-----------------------------")
    print("\n")
    print(res1)
    print("\n")
    print("-----------------------------")

    cash = winloss(res,bet)
    if cash==0:
      print("You've lost")
    else:
      print(f"Congratulations! You've Won ${cash}.")
    balance+=cash

    print("-----------------------------")

  print("Womp Womp! You've lost all your money")
  exit()



if __name__ == "__main__":
  main()