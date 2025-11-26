""" import random

round = 16 
# key_size = 
block_size = 64
subkey_size = block_size // 2
plain_text = random.getrandbits(block_size)
# subkeys = [random.getrandbits(subkey_size) for _ in range(round)]
subkey = random.getrandbits(subkey_size)

# print(subkeys)

# first phase
def initial_permutation(input_bits):
    # Placeholder for the actual initial permutation logic
    return input_bits

# second phase
def feistel_function(right_half, subkey):
    return (right_half ^ subkey)


def round_function(input_block, subkey):
    # separar em metades de 32 bits
    left = (input_block >> 32) & 0xFFFFFFFF
    right = input_block & 0xFFFFFFFF

    for i in range(round):
        temp = right
        # aplicar função Feistel sobre a metade direita com a subchave da rodada
        f_out = feistel_function(right, subkey) & 0xFFFFFFFF
        # new right is left XOR f_out
        right = left ^ f_out
        left = temp

        # keep halves within 32 bits
        left &= 0xFFFFFFFF
        right &= 0xFFFFFFFF

    # combinate halfs back into 64 bits
    return (left << 32) | right

def decrypt_round_function(input_block, subkey):
    # separar em metades de 32 bits
    left = (input_block >> 32) & 0xFFFFFFFF
    right = input_block & 0xFFFFFFFF

    for i in range(round):
        temp = left
        # aplicar função Feistel sobre a metade esquerda com a subchave da rodada
        f_out = feistel_function(left, subkey) & 0xFFFFFFFF
        # new left is right XOR f_out
        left = right ^ f_out
        right = temp

        # keep halves within 32 bits
        left &= 0xFFFFFFFF
        right &= 0xFFFFFFFF

    # combinate halfs back into 64 bits
    return (left << 32) | right

# third phase
def final_permutation(input_bits):
    # Placeholder for the actual final permutation logic
    return input_bits
'''
def des_encrypt(plain_text, subkeys):
    permuted_input = initial_permutatiomn(plain_text)
    round_output = round_function(permuted_input, subkeys)
    cipher_text = final_permutation(round_output)
    return cipher_text

def des_decrypt(cipher_text, subkeys):
    permuted_input = initial_permutatiomn(cipher_text)
    round_output = round_function(permuted_input, subkeys[::-1])
    plain_text = final_permutation(round_output)
    return plain_text

# Example usage
plain_text = b'example'  # Placeholder for actual 64-bit input
# subkeys = [random.getrandbits(subkey_size) for _ in range(round)]
cipher_text = des_encrypt(plain_text, subkey)
decrypted_text = des_decrypt(cipher_text, subkey)
print("Plain text:", plain_text)
print("Cipher text:", cipher_text)
print("Decrypted text:", decrypted_text)
'''

# example only feistel function
# plain_text = b'example'  # Placeholder for actual 64-bit input
cipher_text = round_function(plain_text, subkey)
print("Plain text:", hex(plain_text))
print("Cipher text:", hex(cipher_text))
print("Decrypted text:", hex(decrypt_round_function(cipher_text, subkey)))

"""



import random
rounds = 16
block_size = 64  # bits

key = random.getrandbits(32)
print("Key:", hex(key))

def feistel_encrypt(block, key):
    left_half = block >> 32
    right_half = block & 0xFFFFFFFF
    # print(hex(left_half), hex(right_half))
    for round in range(rounds):
        og_right = right_half
        right_round = round_function(right_half, key)
        right_half = left_half ^ right_round
        left_half = og_right

        left_half &= 0xFFFFFFFF
        right_half &= 0xFFFFFFFF
    return (right_half << 32) | left_half

def round_function(half_block, key):
    # print(hex(key^half_block))
    return key ^ half_block

ciphertext = (hex(feistel_encrypt(0x0123456789ABCDEF, key)))

# print("Ciphertext:", ciphertext)


def feistel_decrypt(block, key):
    left_half = block >> 32
    right_half = block & 0xFFFFFFFF
    for round in range(rounds):
        og_right = right_half
        right_round = round_function(right_half, key)
        right_half = left_half ^ right_round
        left_half = og_right

    return (right_half << 32) | left_half

cipher_int = int(ciphertext, 16)
plaintext = hex(feistel_decrypt(cipher_int, key))

# print("Plaintext:", plaintext)



plaintexts = [
    0x0123456789ABCDEF,
    0xFEDCBA9876543210,
    0x0F0F0F0F0F0F0F0F,
    0xFFFFFFFF00000000
]

for pt in plaintexts:
    ct = feistel_encrypt(pt, key)
    dt = feistel_decrypt(ct, key)
    print(f"Plaintext : {hex(pt)}")
    print(f"Ciphertext: {hex(ct)}")
    print(f"Decrypted : {hex(dt)}")
    print(f"Correct?  : {dt == pt}")
    print("-" * 40)