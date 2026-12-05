import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))
from main import tinh_diem_tb, xep_loai

assert tinh_diem_tb(8, 7) == 7.5
assert tinh_diem_tb(9.0, 9.5) == 9.25
assert xep_loai(8.5) == "Gioi"
assert xep_loai(7.0) == "Kha"
assert xep_loai(5.5) == "Trung binh"
assert xep_loai(4.0) == "Yeu"

print("Tat ca kiem thu deu dat!")
