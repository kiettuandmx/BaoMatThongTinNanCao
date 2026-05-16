from SinhVien import SinhVien


class QuanLySinhVien:
    def __init__(self):
        self.danh_sach_sinh_vien = []

    def them_sinh_vien(self, sinh_vien):
        self.danh_sach_sinh_vien.append(sinh_vien)

    def cap_nhat_sinh_vien(self, id):
        for sinh_vien in self.danh_sach_sinh_vien:
            if sinh_vien.id == id:
                sinh_vien.ten = input("Nhap ten moi: ")
                sinh_vien.gioi_tinh = input("Nhap gioi tinh moi: ")
                sinh_vien.chuyen_nganh = input("Nhap chuyen nganh moi: ")
                sinh_vien.diem_trung_binh = float(input("Nhap diem trung binh moi: "))
                return
        print("Khong tim thay sinh vien.")

    def xoa_sinh_vien(self, id):
        for sinh_vien in self.danh_sach_sinh_vien:
            if sinh_vien.id == id:
                self.danh_sach_sinh_vien.remove(sinh_vien)
                return
        print("Khong tim thay sinh vien.")

    def tim_kiem_theo_ten(self, ten):
        for sinh_vien in self.danh_sach_sinh_vien:
            if ten.lower() in sinh_vien.ten.lower():
                sinh_vien.hien_thi()

    def sap_xep_theo_diem_trung_binh(self):
        self.danh_sach_sinh_vien.sort(key=lambda x: x.diem_trung_binh, reverse=True)

    def sap_xep_theo_chuyen_nganh(self):
        self.danh_sach_sinh_vien.sort(key=lambda x: x.chuyen_nganh)

    def hien_thi_danh_sach(self):
        for sinh_vien in self.danh_sach_sinh_vien:
            sinh_vien.hien_thi()
