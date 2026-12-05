import csv

def tinh_diem_tb(diem1, diem2):
    return (diem1 + diem2) / 2

def xep_loai(diem_tb):
    if diem_tb >= 8:
        return "Gioi"
    elif diem_tb >= 6.5:
        return "Kha"
    elif diem_tb >= 5:
        return "Trung binh"
    else:
        return "Yeu"

def main():
    danh_sach = []
    with open("data/sinhvien.csv", "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for dong in reader:
            ma = dong["ma_sv"]
            ten = dong["ho_ten"]
            diem1 = float(dong["diem_python"])
            diem2 = float(dong["diem_cSDL"])
            diem_tb = tinh_diem_tb(diem1, diem2)
            loai = xep_loai(diem_tb)
            danh_sach.append([ma, ten, diem_tb, loai])

    ket_qua = []
    for sv in danh_sach:
        dong_kq = f"{sv[0]} - {sv[1]} - {round(sv[2], 2)} - {sv[3]}"
        print(dong_kq)
        ket_qua.append(dong_kq)

    diem_cao_nhat = danh_sach[0]
    for sv in danh_sach:
        if sv[2] > diem_cao_nhat[2]:
            diem_cao_nhat = sv

    dong_max = f"Sinh vien co diem cao nhat: {diem_cao_nhat[0]} - {diem_cao_nhat[1]} - {round(diem_cao_nhat[2], 2)}"
    print(dong_max)
    ket_qua.append(dong_max)

    with open("result/ketqua.txt", "w", encoding="utf-8") as out:
        for line in ket_qua:
            out.write(line + "\n")

if __name__ == "__main__":
    main()
