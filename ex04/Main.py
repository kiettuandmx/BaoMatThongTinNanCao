from QuanLySinhVien import QuanLySinhVien


def in_menu():
    print("\n===== CHUONG TRINH QUAN LY SINH VIEN =====")
    print("1. Them sinh vien")
    print("2. Cap nhat thong tin sinh vien theo ID")
    print("3. Xoa sinh vien theo ID")
    print("4. Tim kiem sinh vien theo ten")
    print("5. Sap xep sinh vien theo diem trung binh")
    print("6. Sap xep sinh vien theo chuyen nganh")
    print("7. Hien thi danh sach sinh vien")
    print("0. Thoat")


def nhap_thong_tin_sinh_vien():
    ten = input("Nhap ten sinh vien: ").strip()
    gioi_tinh = input("Nhap gioi tinh: ").strip()
    chuyen_nganh = input("Nhap chuyen nganh: ").strip()
    diem_trung_binh = float(input("Nhap diem trung binh: "))
    return ten, gioi_tinh, chuyen_nganh, diem_trung_binh


def hien_thi_sinh_vien(ds_sinh_vien):
    if not ds_sinh_vien:
        print("Danh sach sinh vien trong.")
        return

    for sinh_vien in ds_sinh_vien:
        print(
            f"ID: {sinh_vien['id']} | Ten: {sinh_vien['ten']} | Gioi tinh: {sinh_vien['gioi_tinh']} | "
            f"Chuyen nganh: {sinh_vien['chuyen_nganh']} | Diem TB: {sinh_vien['diem_trung_binh']} | "
            f"Hoc luc: {sinh_vien['hoc_luc']}"
        )


def main():
    quan_ly = QuanLySinhVien()

    while True:
        in_menu()
        lua_chon = input("Chon chuc nang: ").strip()

        if lua_chon == "1":
            thong_tin = nhap_thong_tin_sinh_vien()
            sinh_vien = quan_ly.them_sinh_vien(*thong_tin)
            print(f"Da them sinh vien co ID: {sinh_vien.id}")
        elif lua_chon == "2":
            ma_sinh_vien = int(input("Nhap ID sinh vien can cap nhat: "))
            thong_tin = nhap_thong_tin_sinh_vien()
            if quan_ly.cap_nhat_sinh_vien(ma_sinh_vien, *thong_tin):
                print("Cap nhat thanh cong.")
            else:
                print("Khong tim thay sinh vien.")
        elif lua_chon == "3":
            ma_sinh_vien = int(input("Nhap ID sinh vien can xoa: "))
            if quan_ly.xoa_sinh_vien(ma_sinh_vien):
                print("Xoa sinh vien thanh cong.")
            else:
                print("Khong tim thay sinh vien.")
        elif lua_chon == "4":
            ten_can_tim = input("Nhap ten sinh vien can tim: ").strip()
            ket_qua = [sinh_vien.to_dict() for sinh_vien in quan_ly.tim_kiem_theo_ten(ten_can_tim)]
            hien_thi_sinh_vien(ket_qua)
        elif lua_chon == "5":
            quan_ly.sap_xep_theo_diem()
            print("Da sap xep theo diem trung binh.")
        elif lua_chon == "6":
            quan_ly.sap_xep_theo_chuyen_nganh()
            print("Da sap xep theo chuyen nganh.")
        elif lua_chon == "7":
            hien_thi_sinh_vien(quan_ly.hien_thi_danh_sach())
        elif lua_chon == "0":
            print("Tam biet.")
            break
        else:
            print("Lua chon khong hop le. Vui long thu lai.")


if __name__ == "__main__":
    main()

