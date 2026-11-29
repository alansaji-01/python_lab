"""End-to-end verification for all 32 Python practical exercises.

Run from any directory with: python tests/verify_all.py
The tests use temporary working data and do not modify the repository's sample files.
"""
from __future__ import annotations

import ast
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROGRAMS = [
    "01_unique_sorted_crops.py", "02_vegetable_bill_discount.py",
    "03_student_total_average_grade.py", "04_bank_account_deposit_withdraw.py",
    "05_file_line_word_count.py", "06_voting_age_custom_exception.py",
    "07_sqlite_insert_display_students.py", "08_sqlite_update_course_delete_record.py",
    "09_second_largest_tuple.py", "10_medicine_price_dictionary.py",
    "11_employee_salary_increment.py", "12_rectangle_area_perimeter_compare.py",
    "13_copy_file_uppercase.py", "14_module_circle_area_factorial.py",
    "15_sqlite_products_above_500.py", "16_sqlite_search_product_exception.py",
    "17_count_vowels_consonants.py", "18_separate_even_odd_numbers.py",
    "19_book_price_discount.py", "20_inheritance_constructor_chaining.py",
    "21_csv_student_average_marks.py",
    "22_exception_handling_try_except_else_finally.py",
    "23_sqlite_issue_book.py", "24_sqlite_fetch_all_records.py",
    "25_recursive_and_iterative_factorial_fibonacci.py",
    "26_filter_temperature_list_comprehension.py",
    "27_patient_bill_insurance_deduction.py",
    "28_calculator_class_operations.py", "29_activity_log_datetime.py",
    "30_module_square_cube.py", "31_sqlite_count_attendance.py",
    "32_sqlite_monthly_expense_sum.py",
]
INPUTS = {
    "02_vegetable_bill_discount.py": "12\n50\n",
    "05_file_line_word_count.py": "",
    "06_voting_age_custom_exception.py": "16\n",
    "10_medicine_price_dictionary.py": "Dolo\n",
    "14_module_circle_area_factorial.py": "7\n5\n",
    "16_sqlite_search_product_exception.py": "Bag\n",
    "17_count_vowels_consonants.py": "Python\n",
    "22_exception_handling_try_except_else_finally.py": "10\n0\n",
    "23_sqlite_issue_book.py": "1\n",
    "29_activity_log_datetime.py": "Login\n",
    "30_module_square_cube.py": "4\n",
}

class PythonLabVerification(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.work = Path(cls.temp.name)
        for source in ROOT.iterdir():
            if source.is_file() and (source.suffix == ".py" or source.name in {"input.txt", "source.txt", "marks.csv"}):
                shutil.copy2(source, cls.work / source.name)
        missing = [name for name in PROGRAMS if not (cls.work / name).is_file()]
        if missing:
            raise AssertionError(f"Missing exercise files: {missing}")

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def run_program(self, filename, user_input=None):
        result = subprocess.run(
            [sys.executable, str(self.work / filename)],
            cwd=self.work,
            input=INPUTS.get(filename, "") if user_input is None else user_input,
            text=True,
            capture_output=True,
            timeout=10,
        )
        self.assertEqual(result.returncode, 0, msg=f"{filename} failed.\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}")
        return result.stdout

    def test_01_all_32_files_compile(self):
        for filename in PROGRAMS:
            with self.subTest(program=filename):
                source = (self.work / filename).read_text(encoding="utf-8")
                ast.parse(source, filename=filename)
                self.assertIn("Question", source[:500], f"{filename} should include its question")

    def test_02_to_06_core_programs(self):
        self.assertIn("['Coconut', 'Maize', 'Rice', 'Wheat']", self.run_program(PROGRAMS[0]))
        out = self.run_program(PROGRAMS[1])
        self.assertIn("Total Bill: 540.0", out)
        self.assertIn("Grade: A", self.run_program(PROGRAMS[2]))
        self.assertIn("Balance: 4000", self.run_program(PROGRAMS[3]))
        out = self.run_program(PROGRAMS[4])
        self.assertIn("Lines: 2", out)
        self.assertIn("Words: 6", out)
        self.assertEqual((self.work / "output.txt").read_text(), "Lines: 2\nWords: 6")
        self.assertIn("Not eligible for voting", self.run_program(PROGRAMS[5]))

    def test_07_and_08_sqlite_student_workflow(self):
        self.assertEqual(self.run_program(PROGRAMS[6]).count("MCA"), 1)
        out = self.run_program(PROGRAMS[7])
        self.assertIn("(2, 'Anu', 'MCA')", out)
        self.assertNotIn("Rahul", out)

    def test_09_to_14_programs(self):
        self.assertIn("Second Largest: 50", self.run_program(PROGRAMS[8]))
        self.assertIn("Price: 30", self.run_program(PROGRAMS[9]))
        self.assertIn("Salary: 20700.0", self.run_program(PROGRAMS[10]))
        self.assertIn("Rectangle 1 has larger area", self.run_program(PROGRAMS[11]))
        self.run_program(PROGRAMS[12])
        self.assertEqual((self.work / "target.txt").read_text(), "HELLO PYTHON\nWELCOME TO PROGRAMMING\n")
        out = self.run_program(PROGRAMS[13])
        self.assertIn("Area: 153.938", out)
        self.assertIn("Factorial: 120", out)

    def test_15_and_16_sqlite_product_workflow(self):
        out = self.run_program(PROGRAMS[14])
        self.assertIn("'Bag'", out)
        self.assertIn("'Watch'", out)
        self.assertIn("'Shoes'", out)
        self.assertNotIn("'Pen'", out)
        self.assertIn("Product Found:", self.run_program(PROGRAMS[15]))

    def test_17_to_22_programs(self):
        self.assertIn("'Vowels': 1, 'Consonants': 5", self.run_program(PROGRAMS[16]))
        out = self.run_program(PROGRAMS[17])
        self.assertIn("[2, 4, 6, 8, 10, 12, 14]", out)
        self.assertIn("[1, 3, 5, 7, 9, 11, 13, 15]", out)
        self.assertIn("Final Price: 1200.0", self.run_program(PROGRAMS[18]))
        self.assertIn("Course: MCA", self.run_program(PROGRAMS[19]))
        out = self.run_program(PROGRAMS[20])
        self.assertIn("Arun Average: 80.0", out)
        self.assertIn("Anu Average: 90.0", out)
        self.assertIn("Cannot divide by zero", self.run_program(PROGRAMS[21]))

    def test_23_and_24_sqlite_book_and_fetchall(self):
        self.assertIn("Book issued successfully", self.run_program(PROGRAMS[22]))
        out = self.run_program(PROGRAMS[23])
        self.assertIn("(1, 'Arun')", out)
        self.assertIn("(3, 'Rahul')", out)

    def test_25_to_30_programs(self):
        out = self.run_program(PROGRAMS[24])
        self.assertIn("Recursive Factorial: 120", out)
        self.assertIn("Loop Factorial: 120", out)
        self.assertIn("[0, 1, 1, 2, 3]", out)
        self.assertIn("[22, 30, 25, 35]", self.run_program(PROGRAMS[25]))
        self.assertIn("Final Bill: 4500.0", self.run_program(PROGRAMS[26]))
        self.assertIn("Division: 2.0", self.run_program(PROGRAMS[27]))
        self.assertIn("Activity logged successfully", self.run_program(PROGRAMS[28]))
        self.assertRegex((self.work / "log.txt").read_text(), r" - Login\\n$")
        out = self.run_program(PROGRAMS[29])
        self.assertIn("Square: 16", out)
        self.assertIn("Cube: 64", out)

    def test_31_and_32_sqlite_aggregates(self):
        out = self.run_program(PROGRAMS[30])
        self.assertIn("Absent : 2", out)
        self.assertIn("Present : 3", out)
        self.assertIn("Total Expense: 15000.0", self.run_program(PROGRAMS[31]))

    def test_invalid_and_boundary_inputs(self):
        self.assertIn("Eligible for voting", self.run_program(PROGRAMS[5], "18\n"))
        self.assertIn("Please enter a valid non-negative age", self.run_program(PROGRAMS[5], "-1\n"))
        self.assertIn("Medicine not available", self.run_program(PROGRAMS[9], "Unknown\n"))
        self.assertIn("Enter valid numbers", self.run_program(PROGRAMS[21], "abc\n2\n"))
        self.assertIn("Program completed", self.run_program(PROGRAMS[21], "10\n2\n"))
        self.assertIn("Invalid input", self.run_program(PROGRAMS[29], "not-a-number\n"))
        self.assertIn("Product not found", self.run_program(PROGRAMS[15], "NoSuchProduct\n"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
