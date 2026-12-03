# lcm(12,18)

# formula 
# lcm(a,b) = a*b/gcd(a,b)

def gcd(a,b):
    while a != b:
        if a > b:
            a = a-b
        else:
            b = b-a
    return a 

def lcm(a,b):

    # if a > b:
    #     largest = a
    # else:
    #     largest = b

    # for i in range(largest,a*b+1,largest):
    #     if i % a == 0 and i % b == 0:
    #         return i

    g = gcd(a,b)
    result = (a//g)*b
    return result

print(lcm(12,18))