class SinhVien:
    id = 1

    def __init__(self, ten, gioi_tinh, chuyen_nganh, diem_trung_binh):
        self.id = SinhVien.id
        SinhVien.id = SinhVien.id + 1
        self.ten = ten
        self.gioi_tinh = gioi_tinh
        self.chuyen_nganh = chuyen_nganh
        self.diem_trung_binh = diem_trung_binh

    def hoc_luc(self):
        if self.diem_trung_binh >= 8:
            return "Gioi"
        elif self.diem_trung_binh >= 6.5:
            return "Kha"
        elif self.diem_trung_binh >= 5:
            return "Trung binh"
        else:
            return "Yeu"

    def hien_thi(self):
        print(self.id, self.ten, self.gioi_tinh, self.chuyen_nganh, self.diem_trung_binh, self.hoc_luc())
