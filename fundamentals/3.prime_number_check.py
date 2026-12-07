# isPrime(29)

# a prime has exactly 2 factors 1 and itself


# checking beyond the square root is redundant

# O(sqrt(n))


def isPrime(number):
    if number < 2:
        return False
    if number == 2:
        return True
    i = 2
    while i * i <= number:
        if number % i == 0:
            return False
        i += 1
    return True

print(isPrime(30))
print(isPrime(29)) 
