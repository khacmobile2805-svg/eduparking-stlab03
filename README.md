# EduParking – Unit Testing & Assertions (STLab03)

![Python](https://img.shields.io/badge/Python-3.13-blue)
![pytest](https://img.shields.io/badge/pytest-67%20tests-green)
![coverage](https://img.shields.io/badge/coverage-100%25%20line%20%7C%20100%25%20branch-brightgreen)
![mutants](https://img.shields.io/badge/mutants-7%2F7%20killed-brightgreen)

Bộ unit test tự động cho ứng dụng quản lý bãi giữ xe **EduParking** (12 requirement), thực hiện trong bài thực hành STLab03 – học phần **Kiểm thử phần mềm (MTH10332)**, Trường ĐH Khoa học Tự nhiên – ĐHQG-HCM, HK I 2026–2027.

| | |
|---|---|
| **Sinh viên** | Nguyễn Khắc Trọng – 23110217 – 23TTH |
| **Giảng viên** | TS. Trần Anh Tuấn |
| **Công cụ** | Python, pytest, pytest-cov, pytest-html, pandas, openpyxl, matplotlib |

**Quy trình:** Requirement → Test data (EP/BVA) → Unit test (pytest) → Test Report v1 → Defect report → Sửa lỗi (v2) → Regression → Mutation testing.

---

## 1. Kết quả

| Phiên bản | Executed | PASS | FAIL | BLOCKED | Pass rate | Req. covered | Line cov. | Branch cov. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v1 – bản gốc | 67 | 61 | 6 | 0 | 91,0% | 12/12 | 100% | 100% |
| v2 – đã sửa | 67 | 67 | 0 | 0 | 100% | 12/12 | 100% | 100% |

- **Phân loại test:** 17 positive · 23 negative · 27 edge.
- **Kỹ thuật:** AAA, 4 loại assertion (equality, boolean, `pytest.approx`, `pytest.raises(match=...)`), `setup_method`/`teardown_method` cho isolation, 12 hàm `@pytest.mark.parametrize`.
- **Mutation testing trên v2:** 7/7 mutant bị phát hiện – xem [`reports/mutants_v2.csv`](reports/mutants_v2.csv).

## 2. Defect phát hiện trong v1

| ID | Requirement | Mô tả | Root cause | Cách sửa |
|---|---|---|---|---|
| DEF-01 | REQ-02 (ảnh hưởng REQ-10) | Gửi đúng 60/120 phút bị tính thừa 1 giờ | `minutes // 60 + 1` làm tròn xuống rồi cộng 1 | `max(1, -(-minutes // 60))` |
| DEF-02 | REQ-06 | Xe nợ đúng 100.000đ vẫn được vào | So sánh `<=` tại biên | Đổi thành `< DEBT_LIMIT` |
| DEF-03 | REQ-09 | Check-in trùng biển số làm tăng `occupied` | Tăng bộ đếm trước khi kiểm tra `ALREADY_INSIDE` | Kiểm tra trước, tăng sau |
| DEF-04 | REQ-12 | Phụ thu mất vé không cộng vào `revenue` | Cộng doanh thu trước khi cộng phụ thu | Cộng phụ thu rồi mới cộng doanh thu |

Chi tiết (reproduce, expected/actual, severity/priority) trong báo cáo PDF, mục Defect report.

## 3. Cấu trúc repository

```
eduparking-stlab03/
├── 23110217_NguyenKhacTrong_STLab03.ipynb   # Notebook đầy đủ, đã chạy (còn output)
├── parking_app_v1.py                        # Ứng dụng v1 – nguyên văn đề bài
├── parking_app.py                           # Ứng dụng v2 – đã sửa 4 defect
├── test_functions.py                        # 42 test: REQ-01 → REQ-05 (hàm thuần)
├── test_parking.py                          # 25 test: REQ-06 → REQ-12 (lớp ParkingLot)
├── test_report.py                           # Module xuất report của giảng viên (giữ nguyên)
├── requirements.txt
└── reports/
    ├── v1/  ·  v2/                          # test_report.xlsx, dashboard.html, pytest_report.html,
    │                                        # test_execution.csv, junit.xml, coverage.json, chart.png
    └── mutants_v2.csv
```

## 4. Cài đặt và chạy

```bash
git clone https://github.com/khacmobile2805-svg/eduparking-stlab03.git
cd eduparking-stlab03
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python -m pytest -v          # chạy trên parking_app.py (v2) → 67 passed
```

Xuất bộ report (Excel, HTML, CSV, XML, biểu đồ) bằng module của giảng viên:

```bash
python -c "from test_report import build_report; build_report('EduParking v2', 'parking_app', ['test_functions.py', 'test_parking.py'], {f'REQ-{i:02d}': '' for i in range(1, 13)}, 'reports/check')"
```

**Tái hiện toàn bộ quy trình v1 → v2 → mutant:** mở notebook trên Google Colab và chọn *Runtime → Run all*. Notebook tự tạo `parking_app.py` bản v1, xuất report v1, áp dụng bản sửa, xuất report v2 và chạy mutation testing.

## 5. Quy ước đặt tên test

- Lớp: `TestReqNN<Tên>` – ví dụ `TestReq06CanEnter` → ánh xạ tới REQ-06 trong traceability.
- Hàm: `test_positive_…`, `test_negative_…`, `test_edge_…` → phân loại test trong report.
- Expected được tính tay từ requirement (test oracle), không lấy từ output của ứng dụng.

---

<sub>Ghi chú: bài làm có sử dụng công cụ AI hỗ trợ, đã khai báo trong báo cáo.</sub>
