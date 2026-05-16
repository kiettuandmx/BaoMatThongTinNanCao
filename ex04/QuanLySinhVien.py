from SinhVien import SinhVien


class QuanLySinhVien:
    def __init__(self):
        self.danh_sach = []

    def them_sinh_vien(self, ten, gioi_tinh, chuyen_nganh, diem_trung_binh):
        sinh_vien = SinhVien(ten, gioi_tinh, chuyen_nganh, diem_trung_binh)
        self.danh_sach.append(sinh_vien)
        return sinh_vien

    def tim_theo_id(self, ma_sinh_vien):
        for sinh_vien in self.danh_sach:
            if sinh_vien.id == ma_sinh_vien:
                return sinh_vien
        return None

    def cap_nhat_sinh_vien(self, ma_sinh_vien, ten, gioi_tinh, chuyen_nganh, diem_trung_binh):
        sinh_vien = self.tim_theo_id(ma_sinh_vien)
        if sinh_vien is None:
            return False
        sinh_vien.cap_nhat(ten, gioi_tinh, chuyen_nganh, diem_trung_binh)
        return True

    def xoa_sinh_vien(self, ma_sinh_vien):
        sinh_vien = self.tim_theo_id(ma_sinh_vien)
        if sinh_vien is None:
            return False
        self.danh_sach.remove(sinh_vien)
        return True

    def tim_kiem_theo_ten(self, ten_can_tim):
        keyword = ten_can_tim.lower()
        return [sinh_vien for sinh_vien in self.danh_sach if keyword in sinh_vien.ten.lower()]

    def sap_xep_theo_diem(self):
        self.danh_sach.sort(key=lambda sinh_vien: sinh_vien.diem_trung_binh, reverse=True)

    def sap_xep_theo_chuyen_nganh(self):
        self.danh_sach.sort(key=lambda sinh_vien: (sinh_vien.chuyen_nganh.lower(), sinh_vien.ten.lower()))

    def hien_thi_danh_sach(self):
        return [sinh_vien.to_dict() for sinh_vien in self.danh_sach]

