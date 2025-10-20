def tetration(base, exponent):
    if exponent == 0:
        return 1
    else:
        result = 1
        for _ in range(exponent):
            result <<= base
        return result

result = tetration(2, 6)
print(result)