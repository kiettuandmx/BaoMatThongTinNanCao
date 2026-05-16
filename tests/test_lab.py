import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "ex04"))

from ex02_02 import circle_area
from ex02_03 import is_even
from ex02_04 import filtered_numbers
from ex02_05 import calculate_weekly_salary
from ex02_06 import build_matrix
from ex02_08 import filter_binary_divisible_by_five
from ex02_09 import is_prime
from ex02_10 import reverse_text
from ex03.ex03_01 import sum_even_numbers
from ex03.ex03_05 import count_occurrences
from ex03.ex03_06 import remove_key
from ex04.SinhVien import SinhVien
from ex04.QuanLySinhVien import QuanLySinhVien


class Ex02Tests(unittest.TestCase):
    def test_circle_area_uses_pi_314(self):
        self.assertAlmostEqual(circle_area(2), 12.56)

    def test_is_even_detects_even_numbers(self):
        self.assertTrue(is_even(10))
        self.assertFalse(is_even(7))

    def test_filtered_numbers_match_rule(self):
        result = filtered_numbers(2000, 2020)
        self.assertEqual(result, [2002, 2009, 2016])

    def test_weekly_salary_counts_overtime(self):
        self.assertEqual(calculate_weekly_salary(40, 10), 400)
        self.assertEqual(calculate_weekly_salary(50, 10), 530)

    def test_build_matrix(self):
        self.assertEqual(build_matrix(3, 5), [[0, 0, 0, 0, 0], [0, 1, 2, 3, 4], [0, 2, 4, 6, 8]])

    def test_filter_binary_divisible_by_five(self):
        self.assertEqual(filter_binary_divisible_by_five(["0100", "0011", "1010", "1001"]), ["1010"])

    def test_is_prime(self):
        self.assertTrue(is_prime(29))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(21))

    def test_reverse_text(self):
        self.assertEqual(reverse_text("bmttnc"), "cnttmb")


class Ex03Tests(unittest.TestCase):
    def test_sum_even_numbers(self):
        self.assertEqual(sum_even_numbers([1, 2, 3, 4, 5, 6]), 12)

    def test_count_occurrences(self):
        self.assertEqual(count_occurrences(["a", "b", "a"]), {"a": 2, "b": 1})

    def test_remove_key(self):
        self.assertEqual(remove_key({"a": 1, "b": 2}, "a"), {"b": 2})


class Ex04Tests(unittest.TestCase):
    def setUp(self):
        SinhVien.next_id = 1

    def test_student_classification(self):
        self.assertEqual(SinhVien("An", "Nam", "CNTT", 8.5).xep_loai(), "Gioi")
        self.assertEqual(SinhVien("Binh", "Nam", "ATTT", 6.8).xep_loai(), "Kha")
        self.assertEqual(SinhVien("Chi", "Nu", "KTPM", 5.2).xep_loai(), "Trung binh")
        self.assertEqual(SinhVien("Dung", "Nu", "KHMT", 4.0).xep_loai(), "Yeu")

    def test_manager_add_update_delete_search_and_sort(self):
        quan_ly = QuanLySinhVien()
        sv1 = quan_ly.them_sinh_vien("An", "Nam", "CNTT", 7.0)
        sv2 = quan_ly.them_sinh_vien("Binh", "Nu", "ATTT", 8.2)
        sv3 = quan_ly.them_sinh_vien("An Khoa", "Nam", "KTPM", 6.3)

        self.assertEqual([sv1.id, sv2.id, sv3.id], [1, 2, 3])
        self.assertTrue(quan_ly.cap_nhat_sinh_vien(1, "An Nguyen", "Nam", "CNTT", 7.5))
        self.assertEqual(quan_ly.tim_theo_id(1).ten, "An Nguyen")

        ket_qua_tim_kiem = quan_ly.tim_kiem_theo_ten("an")
        self.assertEqual(len(ket_qua_tim_kiem), 2)

        quan_ly.sap_xep_theo_diem()
        self.assertEqual(quan_ly.danh_sach[0].ten, "Binh")

        quan_ly.sap_xep_theo_chuyen_nganh()
        self.assertEqual(quan_ly.danh_sach[0].chuyen_nganh, "ATTT")

        self.assertTrue(quan_ly.xoa_sinh_vien(2))
        self.assertIsNone(quan_ly.tim_theo_id(2))


if __name__ == "__main__":
    unittest.main()
