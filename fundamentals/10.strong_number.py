# isStrong(145)?
# 1! + 4! + 5!
# 1 + 24 + 120 = 145

fact = [1,1,2,6,24,120,720,5040,40320,362880]
def isStrong(n):

    original = n 
    total = 0
    while n != 0:
        digit = n%10
        total += fact[digit]
        n = n//10
    return total == original

print(isStrong(145))
print(isStrong(2))