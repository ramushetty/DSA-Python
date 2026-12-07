# Find all primes up to 10 
# Mark: [T,T,T,T,T,T,T,T,T,T]

# p = 2 : mark 4,6,8,10
# p = 3: mark 9 
# p = 4 already marked, skip

# Primes = [2,3,5,7]

def isPrime(n):
    if n == 2:
        return True
    i = 2
    while i * i < n:
        if n % i == 0:
            return False
        i += 1

    return True

def sieve(n):
    is_prime_list = [True]*(n+1)
    is_prime_list[0] = is_prime_list[1] = False

    p = 2
    while p*p <= n:
        if isPrime(p):
            j = p*p
            while j <= n:
                is_prime_list[j] = False
                j+=p
        p += 1
    return is_prime_list
print(sieve(10))