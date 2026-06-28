history_list= []

try :
 with open("Calculator.txt", "r") as file:
    for line in file:
        line = line.strip()
        parts = line.split(",")

        history = {
            "num1": parts[0],
            "operator": parts[1],
            "num2": parts[2],
            "result": parts[3]   
        }

        history_list.append(history)
except FileNotFoundError:
 pass


def calculator():
   try:
    num1 = float(input("Enter first number : "))
   except ValueError:
    print("Please enter a valid number.")
    return

   operator = input("Enter a operator (+,-,*,/,%,**) : ")

   try:
    num2 = float(input("Enter second number : "))
   except ValueError:
     print("Please enter a valid number.")
     return
               
   if operator == "+" :
        result = num1 + num2
               
   elif operator == "-" :
        result = num1 - num2
               
   elif operator == "*" :
        result = num1 * num2
               
   elif operator == "/" :
        if num2 != 0:
            result = num1 / num2
    
        else:
            print("Cannot divide by zero")
            return
               
   elif operator == "%" :
            result = num1 % num2
            
   elif operator == "**" :
            result = num1 ** num2
               
   else :
        print("Invalid operator")
        return

   print("Result =", result)

   history = {
        "num1": num1,
        "operator": operator,
        "num2": num2,
        "result": result
    }

   history_list.append(history)
   save_history()
   print("History Added Successfully")


def save_history():
    with open("Calculator.txt", "w") as file:
        for history in history_list:
            file.write(f"{history['num1']},{history['operator']},{history['num2']},{history['result']}\n")

def view_history():
    if len(history_list) == 0:
        print("No History Found")
        return
    
    for i in history_list:
        print(f"{i['num1']} {i['operator']} {i['num2']} = {i['result']}")

def clear_history():
     history_list.clear()
     save_history()
     print("History Cleared Successfully")

while True:
   print("1. Calculator")
   print("2. History")
   print("3. clear")
   print("4. Exit")

   try :
    choice = int(input("Enter your choice : "))
   except ValueError :
       print("Please enter a valid number.")
       continue

   if choice == 1:
       calculator()

   elif choice == 2:
       view_history()

   elif choice == 3:
       clear_history()

   elif choice == 4:
        print("Good bye")
        break
       
   else:
    print("Invalid input")
