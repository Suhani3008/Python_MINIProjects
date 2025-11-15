HISTORY_FILE = "history.txt"

def show_history():
    file = open(HISTORY_FILE,'r')
    lines = file.readlines()
    if len(lines)==0:
        print("No history found!")
    else:
        for line in lines:
            print(line.strip())
    file.close()

def clearHistory():
    file = open(HISTORY_FILE,'w')
    file.close()
    print("History cleared!")

def save_to_history(equation,res):
    file = open(HISTORY_FILE,'a')
    file.write(equation + "=" + str(res) + "\n")
    file.close()
    print("Saved to history!")

def calculator(user_input):
    parts = user_input.split()
    if len(parts) != 3:
        print("Invalid input.FORMAT : num1 operator num2 (e.g 8+2)")
        return 
    
    num1 = float(parts[0])
    operator = parts[1]
    num2 = float(parts[2])

    if operator == '+':
        result = num1+num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':       
        result = num1 * num2
    elif operator == '/':
        if num2 == 0:
            print("Error: Division by zero!")
            return
        result = num1 / num2
    else:
        print("Invalid Operator. USE ONLY + - / *")
        return
    
    if int(result) == result:
        result = int(result)
    print("Result : ", result)
    save_to_history(user_input, result)


def main():
    print('---- SIMPLE CALCULATOR (type history,clear or exit) ----')

    while True:
        user_input = input("Enter calulation (4 + 3) or command (history,clear,exit) ")

        if user_input == "exit":
            print("Byee")
            break

        elif user_input == "history":
            show_history()
        
        elif user_input == "clear":
            clearHistory()
        
        else:
            calculator(user_input)

main()