import random
import math

# def extended_gcd(e, phi):
#     if phi == 0:
#         return (e, 1, 0)
#     else:
#         (gcd, x1, y1) = extended_gcd(phi, e % phi)
#         x = y1
#         y = x1 - (e // phi) * y1
#         return (gcd, x, y)

# def modinv(e, phi):
#     (gcd, x, y) = extended_gcd(e, phi)
#     if gcd != 1:
#         print("Modular inverse does not exist")
#         return None
#     else:
#         return (x % phi + phi) % phi
    
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def modinv(e, phi):
    if gcd(e, phi) != 1:
        print("Modular inverse does not exist")
        return None
    
    original_phi = phi
    x0, x1 = 0, 1

    while e > 1:
        q = e // phi
        e, phi = phi, e % phi
        x0, x1 = x1 - q * x0, x0

    return (x1 % original_phi + original_phi) % original_phi
    
def rsa_encrypt(plain_text, e, n):
    cipher_text = pow(plain_text, e, n)
    return cipher_text

def rsa_decrypt(cipher_text, d, n):
    plain_text = pow(cipher_text, d, n)
    return plain_text

def isPrime(n, k=40):
    # using Miller-Rabin primality test
    if n <= 2:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0:
        return False
    
    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2

    for _ in range(k):
        a = random.randint(2, n - 2)
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

bits = 1024

p = random.randrange(2**(bits-1), 2**bits)
while isPrime(p) == False:
    p = random.randrange(2**(bits-1), 2**bits)

q = random.randrange(2**(bits-1), 2**bits)
while isPrime(q) == False or p == q:
    q = random.randrange(2**(bits-1), 2**bits)
# p = 47
# q = 61

print("p:", p)
print("q:", q)
n = p * q
phi = (p - 1) * (q - 1)

while True:
    e = random.randrange(2, phi)
    if math.gcd(e, phi) == 1:
        break

d = modinv(e, phi)

# def save_keys(e, d, n, filename="rsa_keys.txt"):
#     if d is None:
#         raise ValueError("Private exponent d is None; modular inverse failed.")
#     with open(filename, "w", encoding="utf-8") as f:
#         f.write(f"e: {e}\n")
#         f.write(f"d: {d}\n")
#         f.write(f"n: {n}\n")

# # exemplo de uso
# save_keys(e, d, n, "keys.txt")

message = "hello pedro how are you? im fine thankyou!"
message_bytes = message.encode('utf-8')
plain_text = int.from_bytes(message_bytes, byteorder='big')

if plain_text >= n:
    print("Plaintext too large")
    exit(1)

plain_text = random.randint(1, 100)
cipher_text = rsa_encrypt(plain_text, e, n)
decrypted_text = rsa_decrypt(cipher_text, d, n)

print("Plaintext:", plain_text)
print("Encrypted:", cipher_text)
print("Decrypted:", decrypted_text)

decrypted_bytes = decrypted_text.to_bytes((decrypted_text.bit_length() + 7) // 8, byteorder='big')
original_message = decrypted_bytes.decode('utf-8', errors='ignore')
print("Original Message:", original_message)
