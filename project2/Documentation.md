# Project Documentation

## 1. Introduction

The Caesar Cipher Encryption & Decryption Tool is a web-based application developed using Python and Flask. The project demonstrates the implementation of a classical substitution cipher used in cryptography.

The system allows users to encrypt plaintext using a specified shift key and decrypt the generated ciphertext back into its original form.

---

## 2. Objective

To implement a secure and reversible encryption mechanism using Caesar Cipher principles while gaining practical experience in:

- Cryptography fundamentals
- Python programming
- ASCII manipulation
- Web development using Flask

---

## 3. System Architecture

```text
User
 │
 ▼
HTML Form
 │
 ▼
Flask Backend
 │
 ▼
Cipher Module
 │
 ├── Encrypt
 │
 └── Decrypt
 │
 ▼
Result Page
```

---

## 4. Components

### app.py

Backend Responsibilities:

- Initialize Flask server and Handle routes
- Receive user input
- Call encryption and decryption functions
- Render HTML templates

Routes:

| Route     | Method | Purpose                                |
| --------- | ------ | -------------------------------------- |
| /         | GET    | Display homepage                       |
| /res.html | POST   | Process user input and display results |

---

### cipher.py

Responsibilities:

- Encrypt plaintext
- Decrypt ciphertext
- Handle uppercase letters
- Handle lowercase letters
- Handle numeric digits
- Preserve special characters

Functions:

```python
encrypt(text, shift)
decrypt(text, shift)
```

---

### index.html

Provides:

- Message input field
- Shift key input
- Encrypt button

---

### res.html

Displays:

- Original message
- Encrypted message
- Decrypted message

---

### style.css

Provides:

- Responsive layout
- Modern UI design
- Form styling
- Result card styling

---

## 5. Encryption Algorithm

### Uppercase Letters

Formula:

```text
((ASCII - 65) + Shift) % 26 + 65
```

Since 65 is the ACII value of A and 26 is the number of alphabets.

Example:

```text
A → D
```

---

### Lowercase Letters

Formula:

```text
((ASCII - 97) + Shift) % 26 + 97
```

Since 97 is the ACII value of a.

Example:

```text
a → d
```

---

### Numeric Digits

Formula:

```text
((ASCII - ASCII('0')) + Shift) % 10 + ASCII('0')
```

Example:

```text
1 → 4
9 → 2
```

---

### Special Characters

Special characters are not modified.

Example:

```text
!
@
#
$
%
```

remain unchanged.

---

## 6. Decryption Algorithm

The decryption process performs the inverse operation by subtracting the shift value.

Formula:

```text
((Position - Shift) % Range)
```

where Range is:

```text
26 for alphabets
10 for digits
```

---

## 7. Testing

### Test Case 1

Input:

```text
HELLO
Shift = 3
```

Expected Output:

```text
KHOOR
```

---

### Test Case 2

Input:

```text
xyz
Shift = 3
```

Expected Output:

```text
abc
```

---

### Test Case 3

Input:

```text
1234567890
Shift = 3
```

Expected Output:

```text
4567890123
```

---

## 8. Security Considerations

The Caesar Cipher is a historical encryption technique and is not secure against modern attacks.

Limitations:

- Vulnerable to brute-force attacks
- Vulnerable to frequency analysis
- Small keyspace

The cipher is implemented solely for educational and learning purposes.

---

## 9. Conclusion

This project successfully demonstrates the implementation of a Caesar Cipher encryption and decryption system using Python and Flask. It provides hands-on experience with cryptographic concepts, modular arithmetic, ASCII manipulation, and full-stack web development fundamentals.
