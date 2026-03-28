def main():
    while True:
        try:
            first_number = input("Enter First Number\n@>>")
            second_number = input("Enter Second Number\n@>>")
            float(first_number)
            float(second_number)
        except ValueError:
            print("Invalid Input")
            continue
        operation = input("Enter Operation\n@>>")
        if operation == "+":
            answer = float(first_number) + float(second_number)
            break
        elif operation == "-":
            answer = float(first_number) - float(second_number)
            break
        elif operation == "*":
            answer = float(first_number) * float(second_number)
            break
        elif operation == "/":
            if float(second_number) == 0:
                print("Cannot divide by zero")
                continue
            answer = float(first_number) / float(second_number)
            break
        else:
            print("Invalid Operation")
    
    if answer.is_integer():
        answer = int(answer)
    print(f"Answer: {answer}")

if __name__ == "__main__":
    main()