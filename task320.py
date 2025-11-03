a = input("Введіть рядок: ")

a = a.lower().replace(" ", "")# зведення до нижнього регістру, видалення пробілів
if a == a[::-1]:  
    print(True)
else:
    print(False)