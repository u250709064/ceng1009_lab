
#1
def divide(a, b):
 try:
  print("Program is starting")
  result = a / b
  print("Result:", result)
 except ZeroDivisionError:
  print("you cannot make zero division")
 print("finished")
divide(10, 4)
divide(5, 0)

#2
def readposint():
    while True:
        text = input("enter a positive integer:")
        try:
            n=int(text)
            if n >0:
                return n
            else:
                print("is not a positive integer")
        except ValueError:
            print(text, "is not an integer, try again")
number = readposint()
print("the number you entered is", number)

#3
def calculate(text):
    parts=text.split()
    if len(parts)!=3:
        return "hatalı ifade"
    op = parts[1]
    try:
        a=float(parts[0])
        b=float(parts[2])
        if op == "+":
            result= a+b
        elif op == "-":
            result= a-b
        elif op == "*":
            result= a*b
        elif op == "/":
            result= a/b
        else:
            return "unknown operator"
    except ValueError:
      return "not a number"
    except ZeroDivisionError:
      return "sıfıra bölünmez"
    return result
while True:
    text=input("operation(to quit press q): ")
    if text == "q":
        break
    print(calculate(text))

#4
def process(data, index):
 try:
  value = data[index]
  result = 100 / value
 except IndexError:
  print("Geçersiz indeks")
 except ZeroDivisionError:
  print("Sıfıra bölme")
 else:
  print("Sonuç:", result)
 finally:
  print("İşlem tamam")
nums = [4, 0, 5]
process(nums, 0)
process(nums, 1)
process(nums, 7)

#5
prices = {"elma": 10, "muz": 15, "armut": 20}
cart = {"elma": "3", "muz": "iki", "kiraz": "2", "armut": "1"}
def totalCost(prices,cart):
   total = 0
   for item in cart:
       try:
           quantity = int(cart[item])
           total = total + prices[item] * quantity
       except ValueError:
           print("invalid cart item")
       except KeyError:
           print("the key is not found")
   return total
print("total cost is : ",totalCost(prices, cart))


















