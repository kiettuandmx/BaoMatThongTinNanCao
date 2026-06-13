# Lab02 Ex01 Caesar Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Dung `Lab02/ex01` theo giao trinh de tao Flask API ma hoa va giai ma Caesar.

**Architecture:** `Lab02/ex01` gom mot package `cipher/caesar` chua bang chu cai va lop `CaesarCipher`, sau do `api.py` khoi tao `Flask app` va khai bao 2 route `encrypt` va `decrypt`. Kiem tra theo dung giao trinh bang cach chay `api.py` va gui request `POST` tu Postman.

**Tech Stack:** Python, Flask 2.3.2, Postman

---

## File Structure

- Create: `ex01/requirements.txt`
  - Chua duy nhat goi `Flask==2.3.2`.
- Create: `ex01/cipher/caesar/alphabet.py`
  - Khai bao `ALPHABET`.
- Create: `ex01/cipher/caesar/caesar_cipher.py`
  - Chua lop `CaesarCipher` voi 2 ham `encrypt_text` va `decrypt_text`.
- Create: `ex01/cipher/caesar/__init__.py`
  - Export `ALPHABET` va `CaesarCipher`.
- Create: `ex01/api.py`
  - Tao `Flask app`, khoi tao `CaesarCipher`, va khai bao 2 route API.

### Task 1: Tao bo khung `ex01`

**Files:**
- Create: `ex01/requirements.txt`
- Create: `ex01/cipher/`
- Create: `ex01/cipher/caesar/`

- [ ] **Step 1: Tao thu muc `ex01` va thu muc con**

Run:

```powershell
New-Item -ItemType Directory -Path .\ex01
New-Item -ItemType Directory -Path .\ex01\cipher
New-Item -ItemType Directory -Path .\ex01\cipher\caesar
```

Expected: tao duoc 3 thu muc `ex01`, `ex01\cipher`, `ex01\cipher\caesar`.

- [ ] **Step 2: Tao `requirements.txt` dung theo giao trinh**

File: `ex01/requirements.txt`

```txt
Flask==2.3.2
```

- [ ] **Step 3: Kiem tra cau truc vua tao**

Run:

```powershell
Get-ChildItem .\ex01 -Force
Get-ChildItem .\ex01\cipher -Force
Get-Content .\ex01\requirements.txt
```

Expected:
- Co thu muc `cipher`
- Co thu muc `caesar`
- `requirements.txt` chi gom `Flask==2.3.2`

- [ ] **Step 4: Commit**

```bash
git add ex01/requirements.txt
git commit -m "[add] lab-02 ex01 structure"
```

### Task 2: Tao file `alphabet.py` va `caesar_cipher.py`

**Files:**
- Create: `ex01/cipher/caesar/alphabet.py`
- Create: `ex01/cipher/caesar/caesar_cipher.py`

- [ ] **Step 1: Tao `alphabet.py` dung noi dung giao trinh**

File: `ex01/cipher/caesar/alphabet.py`

```python
from string import ascii_uppercase
ALPHABET = list(ascii_uppercase)
```

- [ ] **Step 2: Tao `caesar_cipher.py` dung noi dung giao trinh**

File: `ex01/cipher/caesar/caesar_cipher.py`

```python
from cipher.caesar import ALPHABET


class CaesarCipher:
    def __init__(self):
        self.alphabet = ALPHABET

    def encrypt_text(self, text: str, key: int) -> str:
        alphabet_len = len(self.alphabet)
        text = text.upper()
        encrypted_text = []
        for letter in text:
            letter_index = self.alphabet.index(letter)
            output_index = (letter_index + key) % alphabet_len
            output_letter = self.alphabet[output_index]
            encrypted_text.append(output_letter)
        return "".join(encrypted_text)

    def decrypt_text(self, text: str, key: int) -> str:
        alphabet_len = len(self.alphabet)
        text = text.upper()
        decrypted_text = []
        for letter in text:
            letter_index = self.alphabet.index(letter)
            output_index = (letter_index - key) % alphabet_len
            output_letter = self.alphabet[output_index]
            decrypted_text.append(output_letter)
        return "".join(decrypted_text)
```

- [ ] **Step 3: Kiem tra lai hai file**

Run:

```powershell
Get-Content .\ex01\cipher\caesar\alphabet.py
Get-Content .\ex01\cipher\caesar\caesar_cipher.py
```

Expected:
- `alphabet.py` dung 2 dong trong giao trinh
- `caesar_cipher.py` co 2 ham `encrypt_text` va `decrypt_text`

- [ ] **Step 4: Commit**

```bash
git add ex01/cipher/caesar/alphabet.py ex01/cipher/caesar/caesar_cipher.py
git commit -m "[add] lab-02 ex01 caesar cipher"
```

### Task 3: Tao `__init__.py`

**Files:**
- Create: `ex01/cipher/caesar/__init__.py`

- [ ] **Step 1: Tao `__init__.py` dung theo giao trinh**

File: `ex01/cipher/caesar/__init__.py`

```python
from .alphabet import ALPHABET
from .caesar_cipher import CaesarCipher
```

- [ ] **Step 2: Kiem tra import package**

Run:

```powershell
Get-Content .\ex01\cipher\caesar\__init__.py
```

Expected: file export dung `ALPHABET` va `CaesarCipher`.

- [ ] **Step 3: Commit**

```bash
git add ex01/cipher/caesar/__init__.py
git commit -m "[add] lab-02 ex01 caesar package"
```

### Task 4: Tao `api.py` voi 2 route Caesar

**Files:**
- Create: `ex01/api.py`

- [ ] **Step 1: Tao `api.py` dung noi dung giao trinh**

File: `ex01/api.py`

```python
from flask import Flask, request, jsonify
from cipher.caesar import CaesarCipher
app = Flask(__name__)

#CAESAR CIPHER ALGORITHM
caesar_cipher = CaesarCipher()


@app.route("/api/caesar/encrypt", methods=["POST"])
def caesar_encrypt():
    data = request.json
    plain_text = data['plain_text']
    key = int(data['key'])
    encrypted_text = caesar_cipher.encrypt_text(plain_text, key)
    return jsonify({'encrypted_message': encrypted_text})


@app.route("/api/caesar/decrypt", methods=["POST"])
def caesar_decrypt():
    data = request.json
    cipher_text = data['cipher_text']
    key = int(data['key'])
    decrypted_text = caesar_cipher.decrypt_text(cipher_text, key)
    return jsonify({'decrypted_message': decrypted_text})


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
```

- [ ] **Step 2: Kiem tra lai toan bo file**

Run:

```powershell
Get-Content .\ex01\api.py
```

Expected:
- Co import `Flask, request, jsonify`
- Co import `CaesarCipher`
- Co 2 route `/api/caesar/encrypt` va `/api/caesar/decrypt`
- Co `app.run(host='0.0.0.0', port=5000, debug=True)`

- [ ] **Step 3: Commit**

```bash
git add ex01/api.py
git commit -m "[add] lab-02 ex01 caesar api"
```

### Task 5: Cai dat va kiem tra dung flow giao trinh

**Files:**
- Verify: `ex01/requirements.txt`
- Verify: `ex01/cipher/caesar/alphabet.py`
- Verify: `ex01/cipher/caesar/caesar_cipher.py`
- Verify: `ex01/cipher/caesar/__init__.py`
- Verify: `ex01/api.py`

- [ ] **Step 1: Cai dat thu vien**

Run:

```powershell
Set-Location .\ex01
pip install -r .\requirements.txt
```

Expected: cai dat duoc `Flask==2.3.2`.

- [ ] **Step 2: Chay `api.py`**

Run trong thu muc `Lab02\ex01`:

```powershell
python .\api.py
```

Expected:
- Flask server chay thanh cong
- Co dia chi `http://127.0.0.1:5000`

- [ ] **Step 3: Kiem tra API encrypt bang request dung giao trinh**

Request:

```text
POST http://127.0.0.1:5000/api/caesar/encrypt
Content-Type: application/json
```

Body:

```json
{
  "plain_text": "HUTECH",
  "key": "3"
}
```

Expected response:

```json
{
  "encrypted_message": "KXWHFK"
}
```

- [ ] **Step 4: Kiem tra API decrypt bang request dung giao trinh**

Request:

```text
POST http://127.0.0.1:5000/api/caesar/decrypt
Content-Type: application/json
```

Body:

```json
{
  "cipher_text": "KXWHFK",
  "key": "3"
}
```

Expected response:

```json
{
  "decrypted_message": "HUTECH"
}
```

- [ ] **Step 5: Commit**

```bash
git add ex01
git commit -m "[add] lab-02 ex01 caesar"
```
