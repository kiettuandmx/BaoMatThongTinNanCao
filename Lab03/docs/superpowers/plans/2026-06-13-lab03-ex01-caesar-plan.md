# Lab03 Ex01 Caesar Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Dung `Lab03/Ex01` theo giao trinh de tao desktop client `PyQt5` cho Caesar Cipher, goi lai API Caesar cua `Lab02`.

**Architecture:** `Ex01` chi dong vai tro desktop client. Giao dien duoc tao bang Qt Designer, sinh ra `ui/caesar.py` tu `ui/caesar.ui`, sau do `caesar_cipher.py` noi cac button voi 2 API `encrypt` va `decrypt` cua `Lab02`.

**Tech Stack:** Python, PyQt5, requests, Qt Designer, pyuic5

---

## File Structure

- Create: `Ex01/requirements.txt`
  - Chua cac goi dung trong giao trinh cho Ex01.
- Create: `Ex01/ui/caesar.ui`
  - File giao dien Qt Designer dung theo bai mau Caesar.
- Create: `Ex01/ui/caesar.py`
  - File sinh tu `caesar.ui` bang `pyuic5`, co them 2 dong `os.environ` cho Qt platform plugin.
- Create: `Ex01/platforms/`
  - Thu muc chua plugin Qt duoc copy tu PyQt5.
- Create: `Ex01/caesar_cipher.py`
  - File chay chinh cua desktop app, noi nut bam voi API Caesar cua `Lab02`.

### Task 1: Tao bo khung Ex01

**Files:**
- Create: `Ex01/requirements.txt`
- Create: `Ex01/ui/`
- Create: `Ex01/platforms/`

- [ ] **Step 1: Tao thu muc `Ex01` va 2 thu muc con**

Run:

```powershell
New-Item -ItemType Directory -Path .\Ex01
New-Item -ItemType Directory -Path .\Ex01\ui
New-Item -ItemType Directory -Path .\Ex01\platforms
```

Expected: tao duoc 3 thu muc `Ex01`, `Ex01\ui`, `Ex01\platforms`.

- [ ] **Step 2: Tao `requirements.txt` dung nhu giao trinh**

File: `Ex01/requirements.txt`

```txt
PyQt5
requests
```

- [ ] **Step 3: Kiem tra file va thu muc da dung vi tri**

Run:

```powershell
Get-ChildItem .\Ex01 -Force
Get-Content .\Ex01\requirements.txt
```

Expected:
- Co `platforms`
- Co `ui`
- `requirements.txt` chi gom `PyQt5` va `requests`

- [ ] **Step 4: Commit**

```bash
git add Ex01/requirements.txt
git commit -m "[add] lab-03 ex01 structure"
```

### Task 2: Tao giao dien Caesar trong Qt Designer

**Files:**
- Create: `Ex01/ui/caesar.ui`

- [ ] **Step 1: Tao giao dien trong Qt Designer dung bo cuc giao trinh**

File muc tieu: `Ex01/ui/caesar.ui`

Noi dung giao dien can co:

```text
Window title: Caesar Cipher
Main heading: CAESAR CIPHER
Label 1: Plain Text:
Label 2: Key:
Label 3: CipherText:
Input 1: QTextEdit dat ten txt_plain_text
Input 2: QLineEdit dat ten txt_key
Input 3: QTextEdit dat ten txt_cipher_text
Button 1: QPushButton text Encrypt dat ten btn_encrypt
Button 2: QPushButton text Decrypt dat ten btn_decrypt
```

- [ ] **Step 2: Luu file dung ten giao trinh**

File phai luu tai:

```text
Ex01/ui/caesar.ui
```

- [ ] **Step 3: Kiem tra lai ten widget**

Can dam bao dung cac ten:

```text
txt_plain_text
txt_key
txt_cipher_text
btn_encrypt
btn_decrypt
```

Expected: ten widget trung voi ten duoc dung trong `caesar_cipher.py`.

- [ ] **Step 4: Commit**

```bash
git add Ex01/ui/caesar.ui
git commit -m "[add] lab-03 ex01 caesar ui"
```

### Task 3: Sinh `ui/caesar.py` va cau hinh Qt platform plugin

**Files:**
- Create: `Ex01/ui/caesar.py`
- Modify: `Ex01/ui/caesar.py`
- Populate: `Ex01/platforms/`

- [ ] **Step 1: Sinh file Python tu `caesar.ui`**

Run trong thu muc `Ex01`:

```powershell
Set-Location .\Ex01
pyuic5 -x .\ui\caesar.ui -o .\ui\caesar.py
```

Expected: tao duoc file `Ex01/ui/caesar.py`.

- [ ] **Step 2: Them 2 dong dau file theo giao trinh**

Chen vao `Ex01/ui/caesar.py` ngay sau dong import PyQt5:

```python
import os
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = "..\\platforms"
```

Expected: `caesar.py` van la file sinh tu dong, chi them 2 dong nay de tro den thu muc `platforms`.

- [ ] **Step 3: Copy plugin Qt vao `platforms`**

Nguon copy theo giao trinh:

```text
<duong_dan_python>\Lib\site-packages\PyQt5\Qt5\plugins\platforms
```

Dich:

```text
Ex01/platforms
```

Expected: trong `Ex01/platforms` co cac file plugin Qt de app desktop chay duoc.

- [ ] **Step 4: Kiem tra file giao dien chay duoc doc lap**

Run:

```powershell
python .\ui\caesar.py
```

Expected: cua so `Caesar Cipher` mo len dung giao dien da thiet ke.

- [ ] **Step 5: Commit**

```bash
git add Ex01/ui/caesar.py Ex01/platforms
git commit -m "[add] lab-03 ex01 generated caesar ui"
```

### Task 4: Viet file `caesar_cipher.py` dung phong cach giao trinh

**Files:**
- Create: `Ex01/caesar_cipher.py`

- [ ] **Step 1: Tao khung file va noi su kien button**

File: `Ex01/caesar_cipher.py`

```python
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.caesar import Ui_MainWindow
import requests


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)
```

- [ ] **Step 2: Them ham `call_api_encrypt` dung giao trinh**

Chen tiep vao `Ex01/caesar_cipher.py`:

```python
    def call_api_encrypt(self):
        url = "http://127.0.0.1:5000/api/caesar/encrypt"
        payload = {
            "plain_text": self.ui.txt_plain_text.toPlainText(),
            "key": self.ui.txt_key.text()
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_cipher_text.setText(data["encrypted_message"])

                msg = QMessageBox()
                msg.setIcon(QMessageBox.Information)
                msg.setText("Encrypted Successfully")
                msg.exec_()
            else:
                print("Error while calling API")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)
```

- [ ] **Step 3: Them ham `call_api_decrypt` va khoi chay chuong trinh**

Chen tiep vao `Ex01/caesar_cipher.py`:

```python
    def call_api_decrypt(self):
        url = "http://127.0.0.1:5000/api/caesar/decrypt"
        payload = {
            "cipher_text": self.ui.txt_cipher_text.toPlainText(),
            "key": self.ui.txt_key.text()
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_plain_text.setText(data["decrypted_message"])

                msg = QMessageBox()
                msg.setIcon(QMessageBox.Information)
                msg.setText("Decrypted Successfully")
                msg.exec_()
            else:
                print("Error while calling API")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
```

- [ ] **Step 4: Kiem tra lai toan bo file**

File day du sau khi hoan thanh phai co dang:

```python
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui.caesar import Ui_MainWindow
import requests


class MyApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.btn_encrypt.clicked.connect(self.call_api_encrypt)
        self.ui.btn_decrypt.clicked.connect(self.call_api_decrypt)

    def call_api_encrypt(self):
        url = "http://127.0.0.1:5000/api/caesar/encrypt"
        payload = {
            "plain_text": self.ui.txt_plain_text.toPlainText(),
            "key": self.ui.txt_key.text()
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_cipher_text.setText(data["encrypted_message"])

                msg = QMessageBox()
                msg.setIcon(QMessageBox.Information)
                msg.setText("Encrypted Successfully")
                msg.exec_()
            else:
                print("Error while calling API")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)

    def call_api_decrypt(self):
        url = "http://127.0.0.1:5000/api/caesar/decrypt"
        payload = {
            "cipher_text": self.ui.txt_cipher_text.toPlainText(),
            "key": self.ui.txt_key.text()
        }
        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                data = response.json()
                self.ui.txt_plain_text.setText(data["decrypted_message"])

                msg = QMessageBox()
                msg.setIcon(QMessageBox.Information)
                msg.setText("Decrypted Successfully")
                msg.exec_()
            else:
                print("Error while calling API")
        except requests.exceptions.RequestException as e:
            print("Error: %s" % e)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec_())
```

- [ ] **Step 5: Commit**

```bash
git add Ex01/caesar_cipher.py
git commit -m "[add] lab-03 ex01 ui caesar"
```

### Task 5: Cai dat va chay kiem tra dung flow giao trinh

**Files:**
- Verify: `Ex01/requirements.txt`
- Verify: `Ex01/ui/caesar.py`
- Verify: `Ex01/caesar_cipher.py`
- External dependency: `..\Lab02\api.py`

- [ ] **Step 1: Cai dat thu vien trong `Ex01`**

Run:

```powershell
Set-Location .\Ex01
pip install -r .\requirements.txt
```

Expected: cai duoc `PyQt5` va `requests`.

- [ ] **Step 2: Chay server Caesar cua `Lab02`**

Run trong thu muc `Lab02`:

```powershell
Set-Location ..\Lab02
python .\api.py
```

Expected: Flask server chay tai `http://127.0.0.1:5000`.

- [ ] **Step 3: Chay desktop client cua `Ex01`**

Run trong thu muc `Lab03\Ex01`:

```powershell
Set-Location ..\Lab03\Ex01
python .\caesar_cipher.py
```

Expected: cua so `CAESAR CIPHER` xuat hien.

- [ ] **Step 4: Thu ma hoa tren giao dien**

Nhap du lieu:

```text
Plain Text: HUTECH
Key: 4
```

Thao tac:

```text
Nhan Encrypt
```

Expected:
- O `CipherText` hien ket qua ma hoa do API tra ve
- Hien thong bao `Encrypted Successfully`

- [ ] **Step 5: Thu giai ma tren giao dien**

Nhap du lieu vao o `CipherText` bang chuoi vua ma hoa, giu nguyen key:

```text
Key: 4
Nhan Decrypt
```

Expected:
- O `Plain Text` hien lai noi dung goc do API tra ve
- Hien thong bao `Decrypted Successfully`

- [ ] **Step 6: Commit**

```bash
git add Ex01
git commit -m "[done] lab-03 ex01 caesar"
```
