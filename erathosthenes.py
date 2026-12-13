# https://en.wikipedia.org/wiki/Sieve_of_Eratosthenes

max = 101
p = set(range(2, max))

for i in range(2, max):
    if not i in p:
        continue

    j = i
    while i * j < max:
        p.discard(i * j)
        j += 1

print(p)
print(len(p))
