# Benchmark Queries — Ho Chi Minh Biography RAG

> File này dùng để đánh giá chất lượng truy xuất (retrieval quality) cho bài nhóm Day 7 — Data Foundations.
>

---

## Dataset

- **Domain:** Historical Knowledge Base / Ho Chi Minh Biography Assistant
- **Main source:** HoChiMinh_Wiki.pdf
- **Language:** Vietnamese
- **Number of knowledge files:** 8 Markdown files
- **Recommended retrieval setting:** `top_k = 3`

---

## Evaluation Rules

Với mỗi query, mỗi strategy sẽ retrieve `top_k = 3` chunks.

Chấm điểm gợi ý:

| Score | Meaning |
|---:|---|
| 2 | Top-3 có chunk đúng chủ đề và câu trả lời khớp gold answer |
| 1 | Top-3 có chunk liên quan nhưng câu trả lời còn thiếu hoặc chunk đúng không nằm top-1 |
| 0 | Top-3 không có chunk liên quan hoặc câu trả lời sai trọng tâm |

Các strategy nên so sánh:

1. `FixedSizeChunker`
2. `SentenceChunker`
3. `RecursiveChunker`
4. `RecursiveChunker + metadata filter`

---

# Benchmark Query Set

## Query 1 — Tên khai sinh và năm sinh

**Query:**  
Hồ Chí Minh tên khai sinh là gì và sinh năm nào?

**Expected topic:**  
`overview`

**Expected period:**  
`1890-1969`

**Gold answer:**  
Hồ Chí Minh tên khai sinh là Nguyễn Sinh Cung, sinh ngày 19 tháng 5 năm 1890.

**Relevant files:**  
- `01_overview_and_roles.md`
- `02_family_background.md`

**Suggested metadata filter:**  
```python
{"topic": "overview"}
```

---

## Query 2 — Quê quán và gia đình

**Query:**  
Quê quán và gia đình của Hồ Chí Minh có những thông tin chính nào?

**Expected topic:**  
`family_background`

**Expected period:**  
`1890-1911`

**Gold answer:**  
Hồ Chí Minh quê ở Kim Liên, Nam Đàn, Nghệ An. Cha của ông là Nguyễn Sinh Sắc, mẹ là Hoàng Thị Loan. Ông có chị là Nguyễn Thị Thanh và anh là Nguyễn Sinh Khiêm.

**Relevant files:**  
- `02_family_background.md`

**Suggested metadata filter:**  
```python
{"topic": "family_background"}
```

---

## Query 3 — Rời Việt Nam năm 1911

**Query:**  
Vì sao Nguyễn Tất Thành rời Việt Nam năm 1911?

**Expected topic:**  
`overseas_activities`

**Expected period:**  
`1911-1923`

**Gold answer:**  
Nguyễn Tất Thành rời Việt Nam năm 1911 với mong muốn ra nước ngoài học hỏi tinh hoa, tiến bộ từ phương Tây và tìm con đường riêng để giải phóng dân tộc.

**Relevant files:**  
- `04_overseas_activities_1911_1923.md`

**Suggested metadata filter:**  
```python
{"topic": "overseas_activities"}
```

---

## Query 4 — Cách mạng Tháng Tám và Tuyên ngôn Độc lập

**Query:**  
Hồ Chí Minh có vai trò gì trong Cách mạng Tháng Tám và sự ra đời nước Việt Nam Dân chủ Cộng hòa?

**Expected topic:**  
`independence_leadership`

**Expected period:**  
`1941-1945`

**Gold answer:**  
Hồ Chí Minh là lãnh đạo chủ chốt của Việt Minh, được cử làm Chủ tịch Chính phủ Lâm thời sau Đại hội quốc dân Tân Trào, và đọc bản Tuyên ngôn Độc lập ngày 2 tháng 9 năm 1945 tại Quảng trường Ba Đình, tuyên bố thành lập nước Việt Nam Dân chủ Cộng hòa.

**Relevant files:**  
- `06_return_to_vietnam_and_independence_1941_1945.md`
- `07_leadership_and_war_1945_1969.md`

**Suggested metadata filter:**  
```python
{"topic": "independence_leadership"}
```

---

## Query 5 — Đóng góp văn hóa

**Query:**  
Ngoài hoạt động chính trị, Hồ Chí Minh còn có đóng góp gì về văn hóa?

**Expected topic:**  
`legacy_works`

**Expected period:**  
`1890-1969`

**Gold answer:**  
Ngoài hoạt động chính trị, Hồ Chí Minh còn là nhà văn, nhà thơ và nhà báo. Ông có nhiều tác phẩm viết bằng tiếng Việt, chữ Hán và tiếng Pháp.

**Relevant files:**  
- `08_personal_life_thought_legacy_and_works.md`
- `01_overview_and_roles.md`

**Suggested metadata filter:**  
```python
{"topic": "legacy_works"}
```

---

# Result Recording Template

Copy bảng dưới đây vào report sau khi chạy benchmark.

| Query ID | Strategy | Top-1 Topic | Expected Topic Found in Top-3? | Score | Notes |
|---|---|---|---|---:|---|
| Q1 | FixedSizeChunker |  |  |  |  |
| Q1 | SentenceChunker |  |  |  |  |
| Q1 | RecursiveChunker |  |  |  |  |
| Q1 | Recursive + Filter |  |  |  |  |
| Q2 | FixedSizeChunker |  |  |  |  |
| Q2 | SentenceChunker |  |  |  |  |
| Q2 | RecursiveChunker |  |  |  |  |
| Q2 | Recursive + Filter |  |  |  |  |
| Q3 | FixedSizeChunker |  |  |  |  |
| Q3 | SentenceChunker |  |  |  |  |
| Q3 | RecursiveChunker |  |  |  |  |
| Q3 | Recursive + Filter |  |  |  |  |
| Q4 | FixedSizeChunker |  |  |  |  |
| Q4 | SentenceChunker |  |  |  |  |
| Q4 | RecursiveChunker |  |  |  |  |
| Q4 | Recursive + Filter |  |  |  |  |
| Q5 | FixedSizeChunker |  |  |  |  |
| Q5 | SentenceChunker |  |  |  |  |
| Q5 | RecursiveChunker |  |  |  |  |
| Q5 | Recursive + Filter |  |  |  |  |

---

# Summary Table Template

| Strategy | Q1 | Q2 | Q3 | Q4 | Q5 | Total |
|---|---:|---:|---:|---:|---:|---:|
| FixedSizeChunker |  |  |  |  |  |  |
| SentenceChunker |  |  |  |  |  |  |
| RecursiveChunker |  |  |  |  |  |  |
| Recursive + Filter |  |  |  |  |  |  |

---

# Notes for Report

Khi viết report, có thể nhận xét theo hướng:

- `FixedSizeChunker` là baseline đơn giản, dễ triển khai nhưng có thể cắt ngang ngữ cảnh.
- `SentenceChunker` giữ câu hoàn chỉnh nên phù hợp hơn với các câu hỏi tiểu sử ngắn.
- `RecursiveChunker` phù hợp với tài liệu lịch sử có heading, paragraph và giai đoạn rõ ràng.
- `RecursiveChunker + metadata filter` có thể tăng precision nếu query được gắn đúng `topic` hoặc `period`, nhưng nếu filter sai thì có thể làm giảm recall.
