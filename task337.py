n = int(input("Введіть номер першого символу: "))
m = int(input("Введіть номер останнього символу: " ))

for i in range(n, m + 1):
    print(chr(i), i)
