# rerverse(1234) -> 4321

def reverse(num):
    rev_num = 0
    if num < 0:
        sign = -1
    else:
        sign = 1
    num = abs(num)
    while num !=  0:
        last_digit = num%10
        rev_num =  (rev_num *10)+last_digit
        num = num // 10
    return rev_num * sign

# 4,43,432,4321

print(reverse(1234))
print(reverse(-1234))
print(reverse(-120))