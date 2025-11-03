text = input("Введіть рядок: ")
text = text.strip()        # прибирає пробіли
text = " ".join(text.split())  # замінює багато пробілів на один
print(text)
