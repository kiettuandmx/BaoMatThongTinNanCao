so_gio_lam = float(input("Nhap so gio lam viec trong tuan: "))
luong_moi_gio = float(input("Nhap luong theo gio: "))

if so_gio_lam <= 44:
    tien_luong = so_gio_lam * luong_moi_gio
else:
    gio_tieu_chuan = 44 * luong_moi_gio
    gio_lam_them = (so_gio_lam - 44) * luong_moi_gio * 1.5
    tien_luong = gio_tieu_chuan + gio_lam_them

print("Tien luong thuc nhan:", tien_luong)
