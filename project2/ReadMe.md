# Caesar Cipher Encryption & Decryption Tool

A web-based encryption and decryption application built using Python and Flask. The project implements the Caesar Cipher algorithm to securely transform plaintext into ciphertext and recover the original text through decryption.

## Project Overview

This application demonstrates the fundamentals of classical cryptography by implementing a Caesar Cipher encryption system. Users can enter a message, choose a shift key, and view both the encrypted and decrypted outputs through a simple web interface.

## Features

- Encrypt text using Caesar Cipher
- Decrypt encrypted text
- User-defined shift key
- Supports uppercase letters
- Supports lowercase letters
- Supports numeric digits
- Preserves spaces and special characters
- Web-based interface using Flask
- Responsive and modern UI

## Technologies Used

- Python 3
- Flask
- HTML5
- CSS3

## Project Structure

```text
project/
│
├── app.py
├── cipher.py
│
├── static/
│   └── style.css
│
└── templates/
    ├── index.html
    └── res.html
```

## Installation

### Clone Repository

```bash
git clone <repository-url>
```

### Navigate to Project Directory

```bash
cd project
```

### Install Flask

```bash
pip install flask
```

### Run Application

```bash
python app.py
```

### Open Browser

```text
http://127.0.0.1:5000
```

## How It Works

1. User enters a message.
2. User specifies a shift key.
3. Application encrypts the message using Caesar Cipher.
4. Encrypted message is displayed.
5. Application decrypts the ciphertext.
6. Original message is recovered and displayed.

## Example

### Input

```text
Message: Hello World!123
Shift: 3
```

### Encrypted Output

```text
Khoor Zruog!456
```

### Decrypted Output

```text
Hello World!123
```

## Cipher Logic

### Alphabet Encryption

```text
A → D
B → E
C → F
```

### Wrap Around

```text
X → A
Y → B
Z → C
```

### Numeric Encryption

```text
1 → 4
2 → 5
9 → 2
```

## Future Enhancements

- Multiple Cipher Support
- File Encryption
- Copy-to-Clipboard Functionality
- Dark/Light Theme Toggle
- Special Characters encryption
- Vigenère Cipher

## Learning Outcomes

This project demonstrates:

- Classical Cryptography Concepts
- Caesar Cipher Implementation
- Character Encoding using ASCII
- Python String Processing
- Flask Backend Development
- Frontend and Backend Integration

## Author

Aibin James Burby

Cyber Security Intern Project 2
