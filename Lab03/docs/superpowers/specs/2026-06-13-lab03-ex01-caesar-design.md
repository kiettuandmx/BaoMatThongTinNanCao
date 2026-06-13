# Lab03 Ex01 Caesar Design

## Muc tieu

Hoan thanh `Lab03/Ex01` dung theo giao trinh bai thuc hanh 01: tao ung dung desktop demo ma hoa Caesar.

Rang buoc da chot:
- Lam tung `Ex`, khong gop nhieu bai.
- Bam dung giao trinh, dung ngon ngu va cau truc code cua giao trinh.
- Giu dung ten file, ten thu muc, va flow chuong trinh theo anh huong dan.
- Khong tu them ham la, utility rieng, service rieng, hay refactor khac phong cach giao trinh.
- Muc tieu la code ra ket qua cuoi cung, nhung van phai giong cach lam trong giao trinh.

## Pham vi

Chi thuc hien `Lab03/Ex01`.

`Ex01` la desktop client `PyQt5` cho Caesar Cipher. Desktop app khong tu cai dat lai thuat toan Caesar trong bai nay. No dong vai tro client va goi lai API Caesar da co tu `Lab02`.

Ngoai pham vi:
- Khong lam `Ex02`, `Ex03` trong tai lieu nay.
- Khong viet lai API Caesar moi trong `Lab03`.
- Khong doi cau truc sang mo hinh kien truc khac.

## Cau truc thu muc

`Lab03` se duoc to chuc theo tung bai thuc hanh:
- `Lab03/Ex01`
- Cac `Ex` khac se lam sau.

Trong `Lab03/Ex01`, cau truc muc tieu la:
- `requirements.txt`
- `caesar_cipher.py`
- `ui/caesar.ui`
- `ui/caesar.py`
- `platforms/`

Neu anh giao trinh the hien them tep bat buoc khac cho `Ex01`, ten tep va vi tri se giu nguyen theo giao trinh.

## Kien truc va luong chuong trinh

`Ex01` di theo mo hinh client-server dung nhu giao trinh:

1. `Lab02` chay `api.py` bang `Flask`.
2. `Lab02` cung cap API Caesar:
   - `POST /api/caesar/encrypt`
   - `POST /api/caesar/decrypt`
3. `Lab03/Ex01` chay ung dung desktop `PyQt5`.
4. Nut `Encrypt` tren giao dien gui `plain_text` va `key` len API encrypt.
5. Nut `Decrypt` tren giao dien gui `cipher_text` va `key` len API decrypt.
6. JSON tra ve duoc do lai len cac o text tuong ung tren giao dien.

Dieu quan trong can giu dung:
- `Ex01` khong tu ma hoa/giai ma tai desktop.
- Desktop chi dong vai tro client goi HTTP request sang API cua `Lab02`.

## Thiet ke giao dien

Giao dien se bam dung giao trinh Caesar:
- Tieu de `CAESAR CIPHER`
- O nhap `Plain Text`
- O nhap `Key`
- O nhap `CipherText`
- Hai nut `Encrypt` va `Decrypt`

Quy trinh giao dien:
1. Tao `ui/caesar.ui` trong Qt Designer.
2. Chuyen `ui/caesar.ui` sang `ui/caesar.py` bang `pyuic5`.
3. Them 2 dong thiet lap `QT_QPA_PLATFORM_PLUGIN_PATH` vao dau file `ui/caesar.py` theo dung huong dan giao trinh de chay plugin Qt tu thu muc `platforms`.

Khong doi ten widget neu giao trinh da dung ten cu the cho cac o nhap va button.

## Thiet ke code

### `ui/caesar.py`

Day la file sinh tu dong tu `caesar.ui`. Khong viet lai theo tay theo kieu khac.

### `caesar_cipher.py`

Phong cach code phai giong giao trinh:
- Dung `class MyApp(QMainWindow)`
- `__init__` tao `Ui_MainWindow`, goi `setupUi(self)`
- Noi su kien:
  - `btn_encrypt.clicked.connect(self.call_api_encrypt)`
  - `btn_decrypt.clicked.connect(self.call_api_decrypt)`
- Ham `call_api_encrypt(self)`:
  - Goi `http://127.0.0.1:5000/api/caesar/encrypt`
  - Gui JSON gom `plain_text` va `key`
  - Neu thanh cong thi do ket qua vao o `CipherText`
- Ham `call_api_decrypt(self)`:
  - Goi `http://127.0.0.1:5000/api/caesar/decrypt`
  - Gui JSON gom `cipher_text` va `key`
  - Neu thanh cong thi do ket qua vao o `Plain Text`
- Khoi chay chuong trinh:
  - `if __name__ == "__main__":`
  - Tao `QApplication`
  - Tao `MyApp`
  - `show()`
  - `sys.exit(app.exec_())`

Khong them:
- helper module
- service layer
- class trung gian
- config file rieng
- validator rieng
- pattern kien truc moi

## Xu ly loi

Muc xu ly loi giu dung kieu giao trinh:
- Neu `response.status_code == 200`:
  - Cap nhat text len giao dien
  - Hien `QMessageBox` thong bao thanh cong
- Neu goi API loi:
  - In thong bao loi don gian ra console
- Neu bi `requests.exceptions.RequestException`:
  - In thong bao loi don gian theo phong cach giao trinh

Khong them:
- retry
- logging framework
- popup loi phuc tap
- xu ly ngoai le nang cao neu giao trinh khong dung

## Thu vien va phu thuoc

Trong `Ex01`, `requirements.txt` giu toi thieu theo giao trinh:
- `PyQt5`
- `requests`

Neu trong qua trinh dung lai giao trinh can them goi phu thuoc toi thieu de chay dung nhu bai hoc, chi them khi co bang chung truc tiep tu anh huong dan cua Ex hien tai.

## Cach kiem tra

Flow kiem tra phai dung giao trinh:

1. Chay `api.py` cua `Lab02`.
2. Chay `caesar_cipher.py` trong `Lab03/Ex01`.
3. Nhap du lieu len giao dien.
4. Bam `Encrypt` va `Decrypt`.
5. Xac nhan:
   - App desktop gui request sang API `Lab02`
   - Ket qua ma hoa/giai ma hien len dung o text
   - MessageBox thanh cong xuat hien

## Tieu chi hoan thanh

`Ex01` duoc xem la hoan thanh khi:
- Cau truc thu muc va ten file dung theo giao trinh.
- Giao dien Caesar dung theo bai huong dan.
- `caesar_cipher.py` viet theo dung phong cach giao trinh.
- App desktop goi duoc API Caesar cua `Lab02`.
- Chuc nang `Encrypt` va `Decrypt` chay duoc theo flow bai hoc.
- Khong co ham, class, hay cau truc la khong can thiet so voi giao trinh.
