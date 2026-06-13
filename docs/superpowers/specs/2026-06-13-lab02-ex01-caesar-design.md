# Lab02 Ex01 Caesar Design

## Muc tieu

Hoan thanh `Lab02/ex01` dung theo giao trinh bai thuc hanh 01: ma hoa, giai ma Caesar bang `Flask`.

Rang buoc da chot:
- Bam dung giao trinh va dung ngon ngu code trong giao trinh.
- Giu dung cau truc file va thu muc theo anh.
- Khong them ham la, class la, helper rieng, service rieng, hay refactor theo kieu khac.
- Neu co anh can thiet ma khong doc duoc thi phai bao lai cho nguoi dung.

## Pham vi

Chi thuc hien `Lab02/ex01`.

`Lab02/ex01` la mot web API dung `Flask`, cung cap 2 API cho ma hoa va giai ma Caesar:
- `POST /api/caesar/encrypt`
- `POST /api/caesar/decrypt`

Ngoai pham vi:
- Khong lam bai khac trong `Lab02`.
- Khong tao giao dien desktop.
- Khong them route khac ngoai 2 route cua Caesar.
- Khong them test framework ngoai cach kiem tra bang Postman trong giao trinh.

## Cau truc thu muc

Cau truc muc tieu dung theo giao trinh:
- `Lab02/ex01/requirements.txt`
- `Lab02/ex01/api.py`
- `Lab02/ex01/cipher/caesar/alphabet.py`
- `Lab02/ex01/cipher/caesar/caesar_cipher.py`
- `Lab02/ex01/cipher/caesar/__init__.py`

Neu trong qua trinh lam co can them thu muc cha `cipher/` de Python import dung, thu muc nay chi dong vai tro chua package `caesar`, khong mo rong cau truc vuot qua giao trinh.

## Kien truc va luong chuong trinh

`Lab02/ex01` di theo flow dung nhu anh giao trinh:

1. `alphabet.py` khai bao bang chu cai:
   - `from string import ascii_uppercase`
   - `ALPHABET = list(ascii_uppercase)`
2. `caesar_cipher.py` dinh nghia lop `CaesarCipher`.
3. `__init__.py` export `ALPHABET` va `CaesarCipher`.
4. `api.py` tao `Flask app`, khoi tao `caesar_cipher = CaesarCipher()`.
5. Route `POST /api/caesar/encrypt`:
   - doc `plain_text` va `key` tu `request.json`
   - goi `caesar_cipher.encrypt_text(plain_text, key)`
   - tra ve `jsonify({'encrypted_message': encrypted_text})`
6. Route `POST /api/caesar/decrypt`:
   - doc `cipher_text` va `key` tu `request.json`
   - goi `caesar_cipher.decrypt_text(cipher_text, key)`
   - tra ve `jsonify({'decrypted_message': decrypted_text})`
7. Chay app bang:
   - `app.run(host='0.0.0.0', port=5000, debug=True)`

## Thiet ke code

### `alphabet.py`

Noi dung phai dung theo giao trinh:

```python
from string import ascii_uppercase
ALPHABET = list(ascii_uppercase)
```

### `caesar_cipher.py`

Phong cach code phai giong giao trinh:
- `from cipher.caesar import ALPHABET`
- `class CaesarCipher:`
- `__init__(self)` gan `self.alphabet = ALPHABET`
- `encrypt_text(self, text: str, key: int) -> str`
- `decrypt_text(self, text: str, key: int) -> str`

Trong 2 ham:
- tinh `alphabet_len = len(self.alphabet)`
- chuyen `text = text.upper()`
- tao danh sach ket qua rong
- duyet tung `letter in text`
- lay `letter_index = self.alphabet.index(letter)`
- tinh `output_index` bang cong hoac tru `key` roi modulo
- lay `output_letter = self.alphabet[output_index]`
- `append`
- `return "".join(...)`

Khong them:
- xu ly chu thuong rieng
- xu ly ky tu dac biet rieng
- helper function
- utility function
- class moi

### `__init__.py`

Noi dung phai export dung giao trinh:

```python
from .alphabet import ALPHABET
from .caesar_cipher import CaesarCipher
```

### `api.py`

Phong cach code phai giong giao trinh:
- `from flask import Flask, request, jsonify`
- `from cipher.caesar import CaesarCipher`
- `app = Flask(__name__)`
- comment `#CAESAR CIPHER ALGORITHM`
- `caesar_cipher = CaesarCipher()`
- route encrypt va decrypt dung ten ham trong giao trinh
- khoi `if __name__ == "__main__":`

## Du lieu vao va du lieu ra

### Encrypt

Request JSON:

```json
{
  "plain_text": "HUTECH",
  "key": "3"
}
```

Response JSON:

```json
{
  "encrypted_message": "KXWHFK"
}
```

### Decrypt

Request JSON:

```json
{
  "cipher_text": "KXWHFK",
  "key": "3"
}
```

Response JSON:

```json
{
  "decrypted_message": "HUTECH"
}
```

## Xu ly du lieu

Theo dung giao trinh:
- Chi dung bang chu cai in hoa A-Z.
- Tat ca text deu duoc `upper()` truoc khi ma hoa/giai ma.
- `key` doc tu JSON va ep kieu `int`.
- Ket qua duoc tra ve qua `jsonify`.

Khong them:
- validation phuc tap
- xu ly ngoai le nang cao
- ho tro bang chu cai khac
- ho tro khoang trang hoac ky tu ngoai alphabet neu giao trinh khong neu

## Thu vien va phu thuoc

`requirements.txt` chi chua dung noi dung trong anh:

```txt
Flask==2.3.2
```

Khong them thu vien khac neu khong co trong giao trinh cua Ex hien tai.

## Cach kiem tra

Flow kiem tra dung giao trinh:

1. Chay `python .\api.py` trong `Lab02/ex01`.
2. Xac nhan app chay tai `http://127.0.0.1:5000`.
3. Mo Postman.
4. Tao bien `base_url = http://127.0.0.1:5000/api`.
5. Tao request `POST {{base_url}}/caesar/encrypt`
   - Header: `Content-Type: application/json`
   - Body raw JSON gom `plain_text` va `key`
6. Bam `Send` va nhan `encrypted_message`.
7. Tao request `POST {{base_url}}/caesar/decrypt`
   - Header: `Content-Type: application/json`
   - Body raw JSON gom `cipher_text` va `key`
8. Bam `Send` va nhan `decrypted_message`.

## Tieu chi hoan thanh

`Lab02/ex01` duoc xem la hoan thanh khi:
- Cau truc file va thu muc dung theo giao trinh.
- `requirements.txt` dung `Flask==2.3.2`.
- `CaesarCipher` co 2 ham `encrypt_text` va `decrypt_text` theo dung flow giao trinh.
- `api.py` cung cap dung 2 route Caesar.
- Chay duoc `python .\api.py`.
- Test Postman tra ve dung `encrypted_message` va `decrypted_message`.
- Khong co code, ham, class, hoac cau truc la khong can thiet so voi giao trinh.
