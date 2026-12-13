# https://en.wikipedia.org/wiki/Sieve_of_Atkin
# Code ported from:
# https://en.wikipedia.org/wiki/Sieve_of_Atkin#Implementation

def sieve_of_atkin(limit):
    # Stores whether each number is prime
    arr = [False] * (limit + 1)

    if limit > 2:
        arr[2] = True
    if limit > 3:
        arr[3] = True

    x = 1
    while x * x <= limit:
        y = 1
        while y * y <= limit:
            # Condition 1
            # n = 4x^2 + y^2
            n = (4 * x * x) + (y * y)
            if n <= limit and (n % 12 == 1 or n % 12 == 5):
                # Flips whether or not its prime
                arr[n] = not arr[n]

            # Condition 2
            # n = 3x^2 + y^2
            n = (3 * x * x) + (y * y)
            if n <= limit and n % 12 == 7:
                arr[n] = not arr[n]

            # Condition 3
            # n = 3x^2 - y^2
            n = (3 * x * x) - (y * y)
            if x > y and n <= limit and n % 12 == 11:
                arr[n] = not arr[n]

            y += 1
        x += 1

    # Marks multiples of squares as non-prime
    i = 5
    while i * i <= limit:
        if arr[i]:
            j = i * i
            while j <= limit:
                arr[j] = False
                j += i * i

        i += 1

    # Stores all prime numbers
    primes = []
    for p in range(2, limit + 1):
        if arr[p]:
            primes.append(p)

    return primes



primes = sieve_of_atkin(100)
print(primes)
print(len(primes))
