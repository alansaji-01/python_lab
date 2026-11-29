# Python Lab

Python Programming for Data Science (P) — MCA Semester III practical programs.

This repository contains all **32 exercises** from the supplied practical record as individual `.py` files. Each file begins with the question in a docstring, followed by its program.

## Programs

| No. | Exercise | File |
|---:|---|---|
| 1 | Remove duplicate crop names and sort alphabetically | [`01_unique_sorted_crops.py`](01_unique_sorted_crops.py) |
| 2 | Vegetable bill with 10% discount | [`02_vegetable_bill_discount.py`](02_vegetable_bill_discount.py) |
| 3 | Student class: calculate total, average and grade | [`03_student_total_average_grade.py`](03_student_total_average_grade.py) |
| 4 | Bank account: deposit, withdraw and minimum balance | [`04_bank_account_deposit_withdraw.py`](04_bank_account_deposit_withdraw.py) |
| 5 | Read a text file and count lines and words | [`05_file_line_word_count.py`](05_file_line_word_count.py) |
| 6 | User-defined exception for voting eligibility | [`06_voting_age_custom_exception.py`](06_voting_age_custom_exception.py) |
| 7 | SQLite: create table, insert and display 3 students | [`07_sqlite_insert_display_students.py`](07_sqlite_insert_display_students.py) |
| 8 | SQLite: update student course and delete a record | [`08_sqlite_update_course_delete_record.py`](08_sqlite_update_course_delete_record.py) |
| 9 | Find second largest number in tuple without sorting | [`09_second_largest_tuple.py`](09_second_largest_tuple.py) |
| 10 | Dictionary: store and search medicine prices | [`10_medicine_price_dictionary.py`](10_medicine_price_dictionary.py) |
| 11 | Employee class: increase salary by 15% | [`11_employee_salary_increment.py`](11_employee_salary_increment.py) |
| 12 | Rectangle class: calculate area and perimeter and compare | [`12_rectangle_area_perimeter_compare.py`](12_rectangle_area_perimeter_compare.py) |
| 13 | Copy file content in uppercase | [`13_copy_file_uppercase.py`](13_copy_file_uppercase.py) |
| 14 | Module: calculate circle area and factorial | [`14_module_circle_area_factorial.py`](14_module_circle_area_factorial.py) |
| 15 | SQLite: display products priced above ₹500 | [`15_sqlite_products_above_500.py`](15_sqlite_products_above_500.py) |
| 16 | SQLite: search product by name with exception handling | [`16_sqlite_search_product_exception.py`](16_sqlite_search_product_exception.py) |
| 17 | Function: count vowels and consonants | [`17_count_vowels_consonants.py`](17_count_vowels_consonants.py) |
| 18 | List: separate even and odd numbers | [`18_separate_even_odd_numbers.py`](18_separate_even_odd_numbers.py) |
| 19 | Book class: apply 20% discount | [`19_book_price_discount.py`](19_book_price_discount.py) |
| 20 | Inheritance: demonstrate constructor chaining | [`20_inheritance_constructor_chaining.py`](20_inheritance_constructor_chaining.py) |
| 21 | CSV: calculate average marks of each student | [`21_csv_student_average_marks.py`](21_csv_student_average_marks.py) |
| 22 | Demonstrate ZeroDivisionError and ValueError | [`22_exception_handling_try_except_else_finally.py`](22_exception_handling_try_except_else_finally.py) |
| 23 | SQLite: issue a book by updating availability | [`23_sqlite_issue_book.py`](23_sqlite_issue_book.py) |
| 24 | SQLite: fetch all records using fetchall() | [`24_sqlite_fetch_all_records.py`](24_sqlite_fetch_all_records.py) |
| 25 | Recursive and loop versions of factorial and Fibonacci | [`25_recursive_and_iterative_factorial_fibonacci.py`](25_recursive_and_iterative_factorial_fibonacci.py) |
| 26 | List comprehension: filter temperatures | [`26_filter_temperature_list_comprehension.py`](26_filter_temperature_list_comprehension.py) |
| 27 | Patient class: calculate bill after insurance deduction | [`27_patient_bill_insurance_deduction.py`](27_patient_bill_insurance_deduction.py) |
| 28 | Calculator class: arithmetic operations | [`28_calculator_class_operations.py`](28_calculator_class_operations.py) |
| 29 | File handling: create date-time activity log | [`29_activity_log_datetime.py`](29_activity_log_datetime.py) |
| 30 | Module: create and import square and cube functions | [`30_module_square_cube.py`](30_module_square_cube.py) |
| 31 | SQLite: count present and absent students | [`31_sqlite_count_attendance.py`](31_sqlite_count_attendance.py) |
| 32 | SQLite: calculate total monthly expenses using SUM() | [`32_sqlite_monthly_expense_sum.py`](32_sqlite_monthly_expense_sum.py) |

## Verify all programs\n\nRun the automated checks for all 32 exercises (syntax, expected output, file handling, SQLite workflows, and selected invalid/boundary inputs):\n\n```bash\npython tests/verify_all.py\n```\n\nGitHub Actions runs the same verification automatically on every push and pull request to `main`.\n\n## Run a program

Use Python 3:

```bash
python 01_unique_sorted_crops.py
```

Companion files from the practical record are included:
- `input.txt` — sample text for Question 5.
- `source.txt` — sample text for Question 13.
- `marks.csv` — sample student marks for Question 21.
- `mymath.py` — module used by Question 14.
- `mymodule.py` — module used by Question 30.

Run Questions 7 before 8 to create the student database, and Question 15 before 16 to create the product database. SQLite database files are created automatically. The programs and sample data are based on the supplied practical record.
