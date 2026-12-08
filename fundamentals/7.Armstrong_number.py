# 153 --> k = 3 digits 
# 1*3 + 5*3 + 3*3 = 153

def count_digits(n):
    count = 0
    while n != 0:
        n = n // 10
        count += 1
    return count

def isArmstrong(num):
    original = num
    k = count_digits(num)
    total = 0
    temp = num
    while temp != 0:
        digit = temp % 10
        # total += digit ** k
        pw = 1
        for _ in range(k):
            pw *= digit
        total += pw
        temp = temp // 10

    return original == total

print(isArmstrong(153))
print(isArmstrong(154))