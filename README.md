# STLab03 – Unit Testing & Assertions (EduParking)

Bài thực hành STLab03, học phần **Kiểm thử phần mềm (MTH10332)**, HK I 2026–2027.
Sinh viên: **Nguyễn Khắc Trọng – MSSV 23110217 – Lớp 23TTH**.

Quy trình: Requirement → Unit Test (pytest) → Test Report v1 → Defect → Fix (v2) → Regression → Mutant.

## Kết quả

| | executed | PASS | FAIL | BLOCKED | pass rate | req covered | line cov | branch cov |
|---|---|---|---|---|---|---|---|---|
| v1 (chưa sửa) | 67 | 61 | 6 | 0 | 91,0% | 12/12 | 100% | 100% |
| v2 (đã sửa)   | 67 | 67 | 0 | 0 | 100%  | 12/12 | 100% | 100% |

- Loại test: 17 positive / 23 negative / 27 edge; 12 hàm dùng `parametrize`; `setup_method` tạo bãi mới cho mỗi test.
- Mutant trên v2: **7/7 bị phát hiện** (`reports/mutants_v2.csv`).

### 4 defect tìm được trong v1

| ID | REQ | Lỗi | Sửa |
|---|---|---|---|
| DEF-01 | REQ-02 (+REQ-10) | `parked_hours`: `minutes // 60 + 1` tính 60 phút thành 2 giờ | `max(1, -(-minutes // 60))` |
| DEF-02 | REQ-06 | `can_enter`: nợ đúng 100.000đ vẫn được vào (`<=`) | `< DEBT_LIMIT` |
| DEF-03 | REQ-09 | `check_in`: check-in trùng vẫn tăng `occupied` | kiểm tra ALREADY_INSIDE trước, tăng sau |
| DEF-04 | REQ-12 | `check_out`: phụ thu mất vé không vào `revenue` | cộng phụ thu trước khi cộng doanh thu |

## Cấu trúc

| File | Nội dung |
|---|---|
| `23110217_NguyenKhacTrong_STLab03.ipynb` | Notebook đã chạy trên Google Colab (còn output) |
| `parking_app_v1.py` | EduParking v1 nguyên văn đề (có lỗi) |
| `parking_app.py` | EduParking v2 (đã sửa 4 defect) |
| `test_functions.py` | 42 test cho hàm thuần (REQ-01 → REQ-05) |
| `test_parking.py` | 25 test cho lớp `ParkingLot` (REQ-06 → REQ-12) |
| `test_report.py` | File xuất report của giảng viên, dùng nguyên văn |
| `reports/v1`, `reports/v2` | Excel, HTML dashboard, pytest-html, CSV, JUnit XML, coverage, biểu đồ |

## Cách chạy

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -v                      # chạy trên parking_app.py (v2): 67 passed
python -c "from test_report import build_report; build_report('EduParking', 'parking_app', ['test_functions.py','test_parking.py'], {f'REQ-{i:02d}': '' for i in range(1,13)}, 'reports/check')"
```

Để tái hiện lần chạy v1: mở notebook trên Colab và chọn *Runtime → Run all* (notebook tự tạo `parking_app.py` bản v1, chạy report v1, áp bản sửa, chạy report v2 và mutant).

> Các file trong `reports/` được sinh lại bằng chính notebook này khi chạy cục bộ; số liệu trùng với lần chạy trên Colab (ảnh trong báo cáo PDF).

## Khai báo sử dụng AI
Có sử dụng trợ lý AI (Claude) hỗ trợ phân tích đề, viết test, notebook và báo cáo. Kết quả lấy từ lần chạy thật, không chỉnh tay.
