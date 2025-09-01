def caesar_encrypt(text, k):
    result = ""
    for ch in text:
        # Nếu là chữ hoa (A-Z)
        if ch.isupper():
            # ord('A') = 65, dịch sang số từ 0-25
            result += chr((ord(ch) - ord('A') + k) % 26 + ord('A'))
        # Nếu là chữ thường (a-z)
        elif ch.islower():
            result += chr((ord(ch) - ord('a') + k) % 26 + ord('a'))
        else:
            # Giữ nguyên ký tự khác (số, khoảng trắng, ...)
            result += ch
    return result

def caesar_decrypt(cipher, k):
    result = ""
    for ch in cipher:
        if ch.isupper():
            result += chr((ord(ch) - ord('A') - k) % 26 + ord('A'))
        elif ch.islower():
            result += chr((ord(ch) - ord('a') - k) % 26 + ord('a'))
        else:
            result += ch
    return result

# --- MAIN ---
k = 7
plaintext = "anhthu"

# Mã hóa
ciphertext = caesar_encrypt(plaintext, k)
print("Plaintext :", plaintext)
print("Ciphertext:", ciphertext)

# Giải mã để kiểm chứng
decrypted = caesar_decrypt(ciphertext, k)
print("Giải mã lại:", decrypted)