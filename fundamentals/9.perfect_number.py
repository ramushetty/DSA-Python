# 28 
# divisors of 28 --> 1,2,4,7,14
# sum of all divisors is perfect number

def isPerfectNumber(num):
    if num <= 1:
        return False

    sum_div = 1
    i = 2
    while i*i <= num:
        if num % i == 0:
            sum_div += i
            if i != num // i:
                sum_div += num // i
        i += 1
    return num == sum_div

print(isPerfectNumber(28))