# Báo Cáo Thực Hành Lab 7: Nền Tảng Dữ Liệu - Embedding & Vector Store

**Học viên:** Đặng Trần Đạt - 2A202600662
**Nhóm:** 024 (cùng Thân Văn Hoàng, Phạm Quang Dũng)  
**Ngày nộp:** 2026-06-05  

---

## 🌟 Điểm Nhấn Của Bài Nộp

- **Hoàn thành 100% Code Logic:** Đã implement thành công toàn bộ TODO trong `src/` (bao gồm `SentenceChunker`, `RecursiveChunker`, `EmbeddingStore`, `KnowledgeBaseAgent`, `compute_similarity`).
- **Pass 42/42 Unit Tests:** Toàn bộ test suite chạy thành công không có bất kỳ lỗi nào.
- **Chiến lược Dữ liệu Hiệu quả (9/10 Score):** Đề xuất và triển khai chiến lược kết hợp `RecursiveChunker` với `Metadata Filter` trên tập tài liệu tiểu sử Hồ Chí Minh. Việc filter theo chủ đề giúp loại bỏ nhiễu và tăng độ chính xác tìm kiếm vượt trội so với baseline (từ 4/10 lên 9/10).
- **Báo Cáo Chi Tiết:** Đã hoàn thành báo cáo đầy đủ theo yêu cầu tại `report/REPORT.md`.

---

## 📂 Cấu Trúc Thư Mục Nộp Bài

```text
├── README.md                           ← File hướng dẫn tổng quan
├── src/                                ← Toàn bộ mã nguồn cốt lõi (Chunking, Store, Agent,...)
├── tests/                              ← Chứa 42 test cases
├── data/                               ← Dữ liệu tài liệu nhóm dạng .md (đã gán metadata topic/period)
└── report/
    └── REPORT.md                       ← Báo cáo chi tiết đánh giá thuật toán và kết quả Benchmark
```

---

## 🚀 Hướng Dẫn Chấm Bài

### 1. Kiểm tra Unit Test (Logic Code)
Thầy/Cô có thể chạy toàn bộ test suite để xác nhận độ chính xác của logic đã triển khai bằng lệnh:
```bash
pip install -r requirements.txt
pytest tests/ -v
```
*(Kết quả kỳ vọng: `============================= 42 passed ==============================`)*

### 2. Đánh giá Báo Cáo & So Sánh Thuật Toán
Thầy/Cô vui lòng xem file **`report/REPORT.md`**. Báo cáo này bao gồm:
- Giải thích chi tiết cách các thuật toán (Regex lookbehind, Recursion) hoạt động.
- Số liệu so sánh Benchmark cụ thể của 4 chiến lược Chunking khác nhau trên 5 queries thực tế.
- Phân tích nguyên nhân thất bại (Failure Analysis) và các bài học sâu sắc rút ra về tầm quan trọng của Metadata so với Model.

---
*Em xin chân thành cảm ơn Thầy/Cô đã dành thời gian đọc và chấm bài!*
