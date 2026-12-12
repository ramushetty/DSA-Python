# isAutomorphic(25)
# 25**2 = 625 --> ends in 25 

# 76**2 = 5776 =  ends in 76

def isAutmorphic(n):
    square_num = n*n

    while n != 0 :
        digit1 = n%10
        digit2 = square_num%10
        if digit1 != digit2:
            return False
        n = n//10
        square_num = square_num//10
    return True

print(isAutmorphic(25))
        