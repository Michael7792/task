n = input().strip()

digits = sorted(n)

# если есть нули, ставим первый ненулевой в начало
if digits[0] == '0':
    for i in range(1, len(digits)):
        if digits[i] != '0':
            digits[0], digits[i] = digits[i], digits[0]
            break

result = ''.join(digits)
print(result)