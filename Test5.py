import random
import time

def r_a(n=100):
    return [random.randint(1,100) for _ in range(n)]

print(r_a())
print(r_a(10))
print(r_a(5))