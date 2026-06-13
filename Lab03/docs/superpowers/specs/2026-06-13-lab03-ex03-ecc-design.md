# Lab03 Ex03 ECC Design

## Muc tieu

Hoan thanh phan `Ex03` cua `Lab03` dung theo giao trinh bai thuc hanh 03: tao ung dung desktop demo cho mat ma ECC.

Rang buoc da chot:
- Giu tuyet doi theo giao trinh.
- Dat file dung vi tri ma anh giao trinh ghi.
- Bam dung flow code trong giao trinh, khong them ham la, class la, helper rieng, hay cau truc ngoai bai.
- Neu co anh can thiet ma khong doc duoc thi phai bao lai cho nguoi dung.

## Pham vi

Chi thuc hien `Ex03` cua `Lab03`.

Bai nay la phan ECC, tiep tuc dat truc tiep trong `Lab03`, mo rong tren `api.py` hien co.

Ngoai pham vi:
- Khong tao thu muc `Ex03` rieng neu giao trinh khong lam vay.
- Khong lam `Ex04`.
- Khong them tinh nang encrypt/decrypt cho ECC neu giao trinh khong co.

## Cau truc thu muc

Theo giao trinh, cac file/phu muc lien quan den ECC se dat truc tiep trong `Lab03`:
- Cap nhat `Lab03/requirements.txt`
- `Lab03/cipher/ecc/ecc_cipher.py`
- `Lab03/cipher/ecc/__init__.py`
- `Lab03/cipher/ecc/keys/`
- Cap nhat `Lab03/api.py`
- `Lab03/ui/ecc.ui`
- `Lab03/ui/ecc.py`
- `Lab03/ecc_cipher.py`

Sau khi generate key thanh cong, trong `Lab03/cipher/ecc/keys/` phai co:
- `privateKey.pem`
- `publicKey.pem`

## Kien truc va luong chuong trinh

`Ex03` di theo flow dung nhu anh giao trinh:

1. Cap nhat `requirements.txt` de them `ecdsa`.
2. Trong `cipher/ecc`, tao lop `ECCCipher`.
3. `ECCCipher` co cac ham:
   - `generate_keys`
   - `load_keys`
   - `sign`
   - `verify`
4. Trong `api.py`, them:
   - `from cipher.ecc import ECCCipher`
   - `ecc_cipher = ECCCipher()`
5. Them 3 route ECC:
   - `GET /api/ecc/generate_keys`
   - `POST /api/ecc/sign`
   - `POST /api/ecc/verify`
6. Tao giao dien `ecc.ui`, sau do sinh `ui/ecc.py`.
7. Tao file `ecc_cipher.py` dong vai tro desktop client goi API ECC bang `requests`.
8. Kiem tra theo dung giao trinh:
   - chay `python .\api.py`
   - chay `python .\ecc_cipher.py`
   - test Generate Keys, Sign, Verify

## Thiet ke giao dien

Theo anh giao trinh, giao dien ECC gom:
- Tieu de `ECC CIPHER`
- Nut `Generate Keys`
- Khu `Information`
- Khu `Signature`
- Nut `Sign`
- Nut `Verify`

Quy trinh giao dien:
1. Tao `ui/ecc.ui` trong Qt Designer.
2. Sinh `ui/ecc.py` bang:
   - `pyuic5 -x .\ui\ecc.ui -o .\ui\ecc.py`
3. Them 2 dong vao dau `ui/ecc.py`:
   - `import os`
   - `os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = "..\\platforms"`

Khong doi ten widget neu giao trinh da dung ten cu the trong code client.

## Thiet ke code backend

### `Lab03/cipher/ecc/ecc_cipher.py`

Theo anh giao trinh, file nay dung:
- `import ecdsa, os`

Va co flow nhu sau:
- Neu thu muc `cipher/ecc/keys` chua ton tai thi tao ra
- `generate_keys(self)`:
  - tao signing key
  - lay verifying key
  - ghi `privateKey.pem`
  - ghi `publicKey.pem`
- `load_keys(self)`:
  - doc `privateKey.pem`
  - doc `publicKey.pem`
  - tra ve `sk, vk`
- `sign(self, message, key)`:
  - ky du lieu bang khoa rieng tu
- `verify(self, message, signature, key)`:
  - xac minh chu ky
  - neu sai thi `return False`

### `Lab03/cipher/ecc/__init__.py`

Noi dung export:

```python
from .ecc_cipher import ECCCipher
```

### `Lab03/api.py`

`api.py` la file duoc cap nhat tiep, khong tao file moi. Theo anh giao trinh, can:
- them `from cipher.ecc import ECCCipher` vao dau file
- them comment `#ECC CIPHER ALGORITHM`
- them `ecc_cipher = ECCCipher()`

Them 3 route:

1. `GET /api/ecc/generate_keys`
   - goi `ecc_cipher.generate_keys()`
   - tra `jsonify({'message': 'Keys generated successfully'})`

2. `POST /api/ecc/sign`
   - doc `message`
   - lay `private_key, _ = ecc_cipher.load_keys()`
   - goi `ecc_cipher.sign(message, private_key)`
   - doi signature sang hex
   - tra `jsonify({'signature': signature_hex})`

3. `POST /api/ecc/verify`
   - doc `message` va `signature`
   - lay `_, public_key = ecc_cipher.load_keys()`
   - doi signature tu hex sang bytes
   - goi `ecc_cipher.verify(message, signature, public_key)`
   - tra `jsonify({'is_verified': is_verified})`

## Thiet ke code frontend

### `Lab03/ecc_cipher.py`

Phong cach code phai giong giao trinh:
- `import sys`
- `from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox`
- `from ui.ecc import Ui_MainWindow`
- `import requests`
- `class MyApp(QMainWindow):`

Noi su kien:
- `btn_gen_keys.clicked.connect(self.call_api_gen_keys)`
- `btn_sign.clicked.connect(self.call_api_sign)`
- `btn_verify.clicked.connect(self.call_api_verify)`

Phai co 3 ham:
- `call_api_gen_keys`
- `call_api_sign`
- `call_api_verify`

Xu ly thanh cong phai giong giao trinh:
- update lai o text
- hien `QMessageBox`

Xu ly loi giu dung kieu giao trinh:
- `print("Error while calling API")`
- `except requests.exceptions.RequestException as e:`
- `print("Error: %s" % e.message)` theo phong cach anh

## Du lieu vao va du lieu ra

### Generate keys

Request:
- `GET /api/ecc/generate_keys`

Response:

```json
{
  "message": "Keys generated successfully"
}
```

### Sign

Request JSON:

```json
{
  "message": ""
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
  "message": "",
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

`Lab03/requirements.txt` phai duoc cap nhat them:

```txt
ecdsa
```

Dong thoi van giu cac goi dang co trong `Lab03`:
- `PyQt5`
- `requests`
- `Flask==2.3.2`
- `rsa>=4.9`

## Cach kiem tra

Flow kiem tra dung giao trinh:

1. Chay `python .\api.py` trong `Lab03`.
2. Chay `python .\ecc_cipher.py`.
3. Tren giao dien:
   - Generate Keys
   - Sign
   - Verify
4. Xac nhan truong hop verify dung cho ket qua thanh cong.
5. Thay doi chu ky, verify lai, xac nhan ket qua that bai.

## Tieu chi hoan thanh

`Ex03` duoc xem la hoan thanh khi:
- File va thu muc dat dung vi tri theo giao trinh.
- `requirements.txt` duoc cap nhat them `ecdsa`.
- Co day du `cipher/ecc`, `ui/ecc.ui`, `ui/ecc.py`, `ecc_cipher.py`.
- Tao duoc `privateKey.pem` va `publicKey.pem` trong `cipher/ecc/keys`.
- `api.py` duoc mo rong dung 3 route ECC.
- Desktop client goi duoc 3 API ECC.
- Generate Keys, Sign, Verify chay dung theo giao trinh.
- Thay doi signature va verify lai cho ra ket qua fail.
- Khong co code, ham, class, hay cau truc la khong can thiet so voi giao trinh.
