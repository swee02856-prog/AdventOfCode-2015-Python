import hashlib

TEXT = "ckczppom"
number = 1

while True:
    result = hashlib.md5((TEXT + str(number)).encode()).hexdigest()
    if result.startswith("000000"):
        break
    number += 1
print(number)