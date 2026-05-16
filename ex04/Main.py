from SinhVien import SinhVien
from QuanLySinhVien import QuanLySinhVien

qlsv = QuanLySinhVien()

while True:
    print("\n===== CHUONG TRINH QUAN LY SINH VIEN =====")
    print("1. Them sinh vien")
    print("2. Cap nhat thong tin sinh vien theo ID")
    print("3. Xoa sinh vien theo ID")
    print("4. Tim kiem sinh vien qua ten")
    print("5. Sap xep danh sach sinh vien theo diem trung binh")
    print("6. Sap xep danh sach sinh vien theo ten chuyen nganh")
    print("7. Hien thi danh sach sinh vien")
    print("0. Thoat")

    lua_chon = input("Nhap lua chon: ")

    if lua_chon == "1":
        ten = input("Nhap ten sinh vien: ")
        gioi_tinh = input("Nhap gioi tinh: ")
        chuyen_nganh = input("Nhap chuyen nganh: ")
        diem_trung_binh = float(input("Nhap diem trung binh: "))
        sinh_vien = SinhVien(ten, gioi_tinh, chuyen_nganh, diem_trung_binh)
        qlsv.them_sinh_vien(sinh_vien)
    elif lua_chon == "2":
        id = int(input("Nhap ID sinh vien can cap nhat: "))
        qlsv.cap_nhat_sinh_vien(id)
    elif lua_chon == "3":
        id = int(input("Nhap ID sinh vien can xoa: "))
        qlsv.xoa_sinh_vien(id)
    elif lua_chon == "4":
        ten = input("Nhap ten sinh vien can tim: ")
        qlsv.tim_kiem_theo_ten(ten)
    elif lua_chon == "5":
        qlsv.sap_xep_theo_diem_trung_binh()
    elif lua_chon == "6":
        qlsv.sap_xep_theo_chuyen_nganh()
    elif lua_chon == "7":
        qlsv.hien_thi_danh_sach()
    elif lua_chon == "0":
        break
    else:
        print("Lua chon khong hop le.")
