# sumDigits(1234)

# o/p --> 4

def sumDigits(n):
    total = 0
    n = abs(n)
    while n != 0:
        total += n % 10
        n = n // 10
    return total


def countDigits(n):
    count = 0
    if n == 0:
        return 1
    n = abs(n)
    while n != 0:
        n = n//10
        count += 1
    return count

print(countDigits(12345))
print(sumDigits(12345))