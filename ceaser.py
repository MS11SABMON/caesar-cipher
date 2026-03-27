def caesar_encrypt(text, key):
    result = ''
    for char in text:
        if char.isupper():
            result += chr(((ord(char) - 65 + key) % 26) + 65)
        elif char.islower():
            result += chr(((ord(char) - 97 + key) % 26) + 97)
        else:
            result += char
    return result

def caesar_decrypt(cipher, key):
    return caesar_encrypt(cipher, -key)

# Example usage
plain = "HELLO"
shift = 3
enc = caesar_encrypt(plain, shift)
dec = caesar_decrypt(enc, shift)
print(f"Encrypted: {enc}")
print(f"Decrypted: {dec}")
print("Abdul Basith:230171601006")
