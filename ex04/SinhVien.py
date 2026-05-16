class SinhVien:
    next_id = 1

    def __init__(self, ten, gioi_tinh, chuyen_nganh, diem_trung_binh, ma_sinh_vien=None):
        if ma_sinh_vien is None:
            self.id = SinhVien.next_id
            SinhVien.next_id += 1
        else:
            self.id = ma_sinh_vien
            if ma_sinh_vien >= SinhVien.next_id:
                SinhVien.next_id = ma_sinh_vien + 1

        self.ten = ten
        self.gioi_tinh = gioi_tinh
        self.chuyen_nganh = chuyen_nganh
        self.diem_trung_binh = diem_trung_binh

    def xep_loai(self):
        if self.diem_trung_binh >= 8:
            return "Gioi"
        if self.diem_trung_binh >= 6.5:
            return "Kha"
        if self.diem_trung_binh >= 5:
            return "Trung binh"
        return "Yeu"

    def cap_nhat(self, ten=None, gioi_tinh=None, chuyen_nganh=None, diem_trung_binh=None):
        if ten is not None:
            self.ten = ten
        if gioi_tinh is not None:
            self.gioi_tinh = gioi_tinh
        if chuyen_nganh is not None:
            self.chuyen_nganh = chuyen_nganh
        if diem_trung_binh is not None:
            self.diem_trung_binh = diem_trung_binh

    def to_dict(self):
        return {
            "id": self.id,
            "ten": self.ten,
            "gioi_tinh": self.gioi_tinh,
            "chuyen_nganh": self.chuyen_nganh,
            "diem_trung_binh": self.diem_trung_binh,
            "hoc_luc": self.xep_loai(),
        }

