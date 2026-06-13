# Lab03 Ex02 RSA Design

## Muc tieu

Hoan thanh phan `Ex02` cua `Lab03` dung theo giao trinh bai thuc hanh 02: tao ung dung desktop demo ma hoa RSA.

Rang buoc da chot:
- Giu tuyet doi theo giao trinh.
- Cac file phai dat dung vi tri ma anh giao trinh ghi.
- Code va flow phai bam theo giao trinh, khong them ham la, class la, helper rieng, hay cau truc ngoai bai.
- Neu co anh can thiet ma khong doc duoc thi phai bao lai cho nguoi dung.

## Pham vi

Chi thuc hien `Ex02` cua `Lab03`.

Bai nay gom ca backend API va frontend desktop trong cung thu muc `Lab03`.

Ngoai pham vi:
- Khong tach sang thu muc `Ex02` rieng neu giao trinh khong lam vay.
- Khong dung server tu `Lab02`.
- Khong bo bot cac tinh nang RSA ma giao trinh da neu.

## Cau truc thu muc

Theo giao trinh, cac thanh phan chinh se dat truc tiep trong `Lab03`:
- `Lab03/requirements.txt`
- `Lab03/api.py`
- `Lab03/rsa_cipher.py`
- `Lab03/ui/rsa.ui`
- `Lab03/ui/rsa.py`
- `Lab03/cipher/rsa/rsa_cipher.py`
- `Lab03/cipher/rsa/__init__.py`
- `Lab03/cipher/rsa/keys/`

`Lab03/cipher/rsa/keys/` phai chua 2 key file sau khi generate thanh cong:
- `publicKey.pem`
- `privateKey.pem`

## Kien truc va luong chuong trinh

`Ex02` la bai tu chua trong `Lab03` va di theo flow dung nhu giao trinh:

1. `requirements.txt` duoc cap nhat them:
   - `Flask==2.3.2`
   - `rsa>=4.9`
2. Trong `cipher/rsa`, tao lop `RSACipher`.
3. `api.py` tao `Flask app`, khoi tao `rsa_cipher = RSACipher()`, va cung cap 5 API:
   - `GET /api/rsa/generate_keys`
   - `POST /api/rsa/encrypt`
   - `POST /api/rsa/decrypt`
   - `POST /api/rsa/sign`
   - `POST /api/rsa/verify`
4. `rsa.ui` duoc thiet ke bang Qt Designer, sau do sinh `ui/rsa.py` bang `pyuic5`.
5. `rsa_cipher.py` dong vai tro desktop client, goi 5 API RSA bang `requests`.
6. Kiem tra theo dung giao trinh:
   - chay `python .\api.py`
   - chay `python .\rsa_cipher.py`
   - thao tac generate key, encrypt, decrypt, sign, verify

## Thiet ke giao dien

Theo anh giao trinh, giao dien RSA gom:
- Tieu de `RSA CIPHER`
- Nut `Generate Keys`
- Khu `Plain Text`
- Khu `CipherText`
- Khu `Information`
- Khu `Signature`
- Cac nut:
  - `Encrypt`
  - `Decrypt`
  - `Sign`
  - `Verify`

Quy trinh giao dien:
1. Tao `ui/rsa.ui` trong Qt Designer.
2. Sinh `ui/rsa.py` bang:
   - `pyuic5 -x .\ui\rsa.ui -o .\ui\rsa.py`
3. Them 2 dong vao dau `ui/rsa.py`:
   - `import os`
   - `os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = "..\\platforms"`

Khong doi ten widget neu giao trinh da su dung ten cu the trong code client.

## Thiet ke code backend

### `Lab03/cipher/rsa/rsa_cipher.py`

File nay chua lop `RSACipher` dung de:
- tao cap key RSA
- doc key tu file
- encrypt
- decrypt
- sign
- verify

Vi anh hien tai chi the hien ro luong goi ham va route API, implementation cu the cua cac ham trong `RSACipher` se phai giu o muc toi thieu phu hop voi giao trinh, khong them abstraction khac.

### `Lab03/cipher/rsa/__init__.py`

Export `RSACipher`:

```python
from .rsa_cipher import RSACipher
```

### `Lab03/api.py`

Phong cach code phai giong giao trinh:
- `from flask import Flask, request, jsonify`
- `from cipher.rsa import RSACipher`
- `app = Flask(__name__)`
- comment `#RSA CIPHER ALGORITHM`
- `rsa_cipher = RSACipher()`

Routes phai dung nhu anh:

1. `GET /api/rsa/generate_keys`
   - goi `rsa_cipher.generate_keys()`
   - tra `jsonify({'message': 'Keys generated successfully'})`

2. `POST /api/rsa/encrypt`
   - doc `message` va `key_type`
   - goi `rsa_cipher.load_keys()`
   - chon key dua tren `key_type`
   - goi `rsa_cipher.encrypt(message, key)`
   - doi sang hex
   - tra `jsonify({'encrypted_message': encrypted_hex})`

3. `POST /api/rsa/decrypt`
   - doc `ciphertext` va `key_type`
   - goi `rsa_cipher.load_keys()`
   - doi ciphertext tu hex sang bytes
   - goi `rsa_cipher.decrypt(ciphertext, key)`
   - tra `jsonify({'decrypted_message': decrypted_message})`

4. `POST /api/rsa/sign`
   - doc `message`
   - lay `private_key`
   - goi `rsa_cipher.sign(message, private_key)`
   - doi sang hex
   - tra `jsonify({'signature': signature_hex})`

5. `POST /api/rsa/verify`
   - doc `message` va `signature`
   - lay `public_key`
   - doi `signature` tu hex sang bytes
   - goi `rsa_cipher.verify(message, signature, public_key)`
   - tra `jsonify({'is_verified': is_verified})`

Khoi chay chuong trinh:
- `if __name__ == "__main__":`
- `app.run(host='0.0.0.0', port=5000, debug=True)`

## Thiet ke code frontend

### `Lab03/rsa_cipher.py`

Phong cach code phai giong giao trinh:
- `import sys`
- `from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox`
- `from ui.rsa import Ui_MainWindow`
- `import requests`
- `class MyApp(QMainWindow):`

Noi su kien:
- `btn_gen_keys.clicked.connect(self.call_api_gen_keys)`
- `btn_encrypt.clicked.connect(self.call_api_encrypt)`
- `btn_decrypt.clicked.connect(self.call_api_decrypt)`
- `btn_sign.clicked.connect(self.call_api_sign)`
- `btn_verify.clicked.connect(self.call_api_verify)`

Phai co 5 ham:
- `call_api_gen_keys`
- `call_api_encrypt`
- `call_api_decrypt`
- `call_api_sign`
- `call_api_verify`

Muc xu ly thanh cong phai giong giao trinh:
- update lai o text tuong ung
- hien `QMessageBox` bao thanh cong

Muc loi giu dung kieu giao trinh:
- `print("Error while calling API")`
- `except requests.exceptions.RequestException as e:`
- `print("Error: %s" % e.message)` theo phong cach anh

## Du lieu vao va du lieu ra

### Generate keys

Request:
- `GET /api/rsa/generate_keys`

Response:

```json
{
  "message": "Keys generated successfully"
}
```

### Encrypt

Request JSON:

```json
{
  "message": "",
  "key_type": "public"
}
```

Response JSON:

```json
{
  "encrypted_message": "<hex>"
}
```

### Decrypt

Request JSON:

```json
{
  "ciphertext": "",
  "key_type": "private"
}
```

Response JSON:

```json
{
  "decrypted_message": ""
}
```

### Sign

Request JSON:

```json
{
  "message": "HUTECH University"
}
```

Response JSON:

```json
{
  "signature": "<hex>"
}
```

### Verify

Request JSON:

```json
{
  "message": "HUTECH University",
  "signature": ""
}
```

Response JSON:

```json
{
  "is_verified": true
}
```

## Thu vien va phu thuoc

`Lab03/requirements.txt` phai duoc cap nhat theo giao trinh de co them:

```txt
Flask==2.3.2
rsa>=4.9
```

Dong thoi van giu cac goi dang duoc dung trong `Lab03` cho phan desktop:
- `PyQt5`
- `requests`

## Cach kiem tra

Flow kiem tra dung giao trinh:

1. Chay `python .\api.py` trong `Lab03`.
2. Xac nhan server chay tren `http://127.0.0.1:5000`.
3. Test Postman/cURL cho 5 API:
   - `generate_keys`
   - `encrypt`
   - `decrypt`
   - `sign`
   - `verify`
4. Xac nhan trong thu muc key da co:
   - `publicKey.pem`
   - `privateKey.pem`
5. Chay `python .\rsa_cipher.py`.
6. Truc tiep thao tac tren giao dien:
   - Generate Keys
   - Encrypt
   - Decrypt
   - Sign
   - Verify

## Tieu chi hoan thanh

`Ex02` duoc xem la hoan thanh khi:
- File va thu muc dat dung vi tri theo giao trinh.
- `requirements.txt` duoc cap nhat dung.
- Co day du package `cipher/rsa`, `api.py`, `rsa.ui`, `rsa.py`, `rsa_cipher.py`.
- Tao duoc 2 key file trong `cipher/rsa/keys`.
- 5 API RSA chay dung.
- Desktop client goi duoc 5 API.
- Chuc nang generate key, encrypt, decrypt, sign, verify hoat dong theo flow giao trinh.
- Khong co code, ham, class, hay cau truc la khong can thiet so voi giao trinh.
