# Assignment 1 - Test Grade Calculator

## Muc tieu
Chuong trinh doc file du lieu lop hoc, kiem tra tinh hop le cua tung dong, cham diem bai thi trac nghiem, tinh thong ke diem, va xuat file ket qua.

## Yeu cau moi truong
- Python 3.9+
- pandas
- numpy

Cai dat thu vien:
```bash
python -m pip install pandas numpy
```

## Cau truc file de nop bai
Dat cac file trong cung mot thu muc:
- `lastname_firstname_grade_the_exams.py` (file code can nop)
- `class1.txt`, `class2.txt`, ... (file du lieu de test)
- `README.md`

Neu ban dang code trong `test.py`, hay doi ten file truoc khi nop:
```bash
ren test.py lastname_firstname_grade_the_exams.py
```

## Cach chay chuong trinh
```bash
python lastname_firstname_grade_the_exams.py
```

Chuong trinh se hoi:
- `Enter a class file to grade (i.e. class1 for class1.txt):`

Ban co the nhap:
- `class1` hoac
- `class1.txt`

## Dinh dang du lieu dau vao
Moi dong hop le co 26 gia tri, phan tach boi dau phay:
- Cot 1: Student ID theo mau `N` + 8 chu so (vd: `N12345678`)
- 25 cot tiep theo: dap an cho 25 cau hoi (A/B/C/D hoac de trong)

Vi du dong hop le:
```text
N12345678,B,A,D,D,C,B,D,A,C,C,D,B,A,B,A,C,B,D,A,C,A,A,B,D,D
```

## Quy tac kiem tra du lieu
Chuong trinh bao loi neu:
- Dong khong co dung 26 gia tri
- Student ID khong dung dinh dang `^N\d{8}$`

Bao cao gom:
- Tong so dong hop le
- Tong so dong khong hop le

## Quy tac cham diem
Answer key:
```text
B,A,D,D,C,B,D,A,C,C,D,B,A,B,A,C,B,D,A,C,A,A,B,D,D
```

Diem moi cau:
- Dung: `+4`
- Bo trong: `0`
- Sai: `-1`

Thong ke duoc in ra:
- Mean (average) score
- Highest score
- Lowest score
- Range of scores
- Median score

## File ket qua
Sau khi cham xong, chuong trinh tao file:
- `<ten_file_goc>_grades.txt`

Vi du:
- `class1.txt` -> `class1_grades.txt`

Moi dong trong file ket qua co dang:
```text
StudentID,Score
```

## Checklist truoc khi nop
- [ ] File code da doi ten thanh `lastname_firstname_grade_the_exams.py`
- [ ] Chay dung voi du lieu mau (`class1`, `class2`)
- [ ] Tao dung cac file `*_grades.txt`
- [ ] Co `README.md` huong dan cach chay
- [ ] Push len dung nhanh mac dinh tren GitHub
