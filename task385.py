m = int(input("Введіть максимальну довжину рядка: "))
text = input("Введіть рядок: ").split()

line = ""
for word in text:
    if len(line) + len(word) + (1 if line else 0) <= m:
        if line:
            line += " "
        line += word
    else:
        print(line)
        line = word

if line:
    print(line)
