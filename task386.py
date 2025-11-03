while True:
    try:
        s = input("Введіть рядок: ").strip()
        if not s:
            break

        r = ""
        z = 0

        for ch in s:
            if ch == '0':
                z += 1
            else:
                l = chr(ord('a') + z)
                r += l
                z = 0

        print(r)

    except EOFError:
        break
