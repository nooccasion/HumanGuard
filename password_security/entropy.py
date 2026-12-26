import math
import string

def calculate_entropy(password): 
    if not isinstance(password, str) or not password:
        return 0

    pool_size = 0


    if any(char.islower() for char in password):
        pool_size += 26  # Lowercase letters

    if any(char.isupper() for char in password):
        pool_size += 26  # Uppercase letters

    if any(char.isdigit() for char in password):
        pool_size += 10  # Digits

    if any(char in string.punctuation for char in password):
        pool_size += len(string.punctuation)  # Punctuation characters

    if pool_size == 0:
        return 0

    entropy = len(password) * math.log2(pool_size)
    return round(entropy, 2)


if __name__ == "__main__":
    password = input("Enter a password: ")
    entropy = calculate_entropy(password)
    print("\nPassword Entropy Analysis")
    print("-------------------------")
    print(f"Estimated entropy: {entropy} bits")