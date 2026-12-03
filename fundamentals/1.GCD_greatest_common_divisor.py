# gcd(48,18) -- > 6

result = -1
def gcd(a,b):
    # iteration until min element
    # for i in range(1,min(a,b)+1):
    #     if a % i == 0 and b % i == 0:
    #         result = i

# Euclidean Algorithm
    # while a != b :
    #     if a > b:
    #         a = a - b
    #     else:
    #         b = b-a 
    # return a

    while b != 0:
        temp = b
        b = a % b
        a = temp 
    return a
# math.gcd(a,b)


print(gcd(48,18))