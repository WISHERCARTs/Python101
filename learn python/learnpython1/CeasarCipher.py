# class CaesarCipher:
#     """Class for Caesar cipher encryption and decryption."""

#     def __init__(self, shift):
#         encoder = [None] * 26
#         decoder = [None] * 26
#         for k in range(26):
#             encoder[k] = chr((k + shift) % 26 + ord('A'))
#             decoder[k] = chr((k - shift) % 26 + ord('A'))
#         self._forward = ''.join(encoder)  # Encryption string
#         self._backward = ''.join(decoder)  # Decryption string

#     def encrypt(self, message):
#         return self._transform(message, self._forward)

#     def decrypt(self, secret):
#         return self._transform(secret, self._backward)

#     def _transform(self, original, code):
#         msg = list(original)
#         for k in range(len(msg)):
#             if msg[k].isupper():
#                 j = ord(msg[k]) - ord('A')
#                 msg[k] = code[j]
#         return ''.join(msg)

# # Example usage:
# cipher = CaesarCipher(3)
# message = "THE EAGLE IS IN PLAY; MEET AT JOE'S."
# coded = cipher.encrypt(message)
# print('Secret:', coded)
# answer = cipher.decrypt(coded)
# print('Message:', answer)

class CaesarCipher:
    """Class for Caesar cipher encryption and decryption with support for both uppercase and lowercase."""

    def __init__(self, shift):
        self.shift = shift
        self._forward_upper = {chr(i): chr((i - ord('A') + shift) % 26 + ord('A')) for i in range(ord('A'), ord('Z') + 1)}
        self._backward_upper = {v: k for k, v in self._forward_upper.items()}

        self._forward_lower = {chr(i): chr((i - ord('a') + shift) % 26 + ord('a')) for i in range(ord('a'), ord('z') + 1)}
        self._backward_lower = {v: k for k, v in self._forward_lower.items()}

    def encrypt(self, message):
        """เข้ารหัสข้อความ"""
        return self._transform(message, self._forward_upper, self._forward_lower)

    def decrypt(self, secret):
        """ถอดรหัสข้อความ"""
        return self._transform(secret, self._backward_upper, self._backward_lower)

    def _transform(self, original, upper_code, lower_code):
        """แปลงข้อความโดยใช้ตารางรหัส"""
        transformed_msg = []
        for char in original:
            if char in upper_code:
                transformed_msg.append(upper_code[char])  # แปลงตัวพิมพ์ใหญ่
            elif char in lower_code:
                transformed_msg.append(lower_code[char])  # แปลงตัวพิมพ์เล็ก
            else:
                transformed_msg.append(char)  # คงค่าเดิมถ้าไม่ใช่ A-Z หรือ a-z
        return ''.join(transformed_msg)

# ทดสอบการใช้งาน
cipher = CaesarCipher(shift=3)

# ทดสอบเข้ารหัส
message = "Hello, World!"
encrypted = cipher.encrypt(message)
print("Encrypted:", encrypted)  # คาดหวังผลลัพธ์: "Khoor, Zruog!"

# ทดสอบถอดรหัส
decrypted = cipher.decrypt(encrypted)
print("Decrypted:", decrypted)  # คาดหวังผลลัพธ์: "Hello, World!"
