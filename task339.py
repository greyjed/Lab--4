while True:
    try:
        expr = input("Введіть вираз: ")
        if not expr:
            break
        print(eval(expr))
    except EOFError:
        break
