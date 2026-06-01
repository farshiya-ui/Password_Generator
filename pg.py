import random
import string
def generate_password(length):
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))
count = int(input("How many passwords? "))
for i in range(1, count + 1):
    length = int(input(f"Length of Password #{i}: "))
    length = max(length, 4)
    print(f"Password #{i}: {generate_password(length)}")