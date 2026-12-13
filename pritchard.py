# I spent hours trying to understand how this one works
# https://en.wikipedia.org/wiki/Sieve_of_Pritchard
# https://www.youtube.com/watch?v=F5l_DCGBIrg

primes = []
wheel_num = 0
wheel = [1]
circ = 1  # Circumference of the wheel

def next_wheel():
    global wheel, wheel_num, circ
    wheel_num += 1

    p = 1
    while True:
        p += 1
        if len(wheel) > 1:
            if p % circ == wheel[1] % circ:
                break
        else:
            if p % circ == 1 % circ:
                break

    new_circ = circ * p
    primes.append(p)

    n = 0
    i = 0
    new_wheel = []
    while n < new_circ:
        n += 1
        if n % circ == wheel[i % len(wheel)] % circ:
            i += 1
            new_wheel.append(n)

    wheel = [num for num in new_wheel if num % p != 0]
    circ = new_circ

# print(f"Wheel({wheel_num}): {wheel}. Circumference: {circ}")
next_wheel()
# print(f"Wheel({wheel_num}): {wheel}. Circumference: {circ}")
next_wheel()
# print(f"Wheel({wheel_num}): {wheel}. Circumference: {circ}")
next_wheel()
# print(f"Wheel({wheel_num}): {wheel}. Circumference: {circ}")
next_wheel()
# print(f"Wheel({wheel_num}): {wheel}. Circumference: {circ}")
next_wheel()
# print(f"Wheel({wheel_num}): {wheel}. Circumference: {circ}")
next_wheel()
# print(f"Wheel({wheel_num}): {wheel}. Circumference: {circ}")

# All numbers in the wheel up to wheel[1]^2 are prime
# Most other numbers are as well so theoretically you could just sieve those
for num in wheel[1:]:
    if num >= (wheel[1] ** 2):
        break
    primes.append(num)

print(f"Primes: {primes}")
print(f"Prime Count: {len(primes)}")
