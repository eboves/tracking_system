def ask_number(question, convert=int):

    while True:
        try:
            num = convert(input(question).strip())
            return num
        except ValueError:
            print("This is not a number.")

