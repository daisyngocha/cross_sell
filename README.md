# Dự đoán nhu cầu mua bảo hiểm xe cơ giới của khách hàng bảo hiểm sức khỏe (Cross-sell)

Bài tập lớn môn **Machine Learning and Data Mining**.

## 1. Bối cảnh nghiệp vụ

Một công ty bảo hiểm đang có tập khách hàng bảo hiểm sức khỏe và muốn bán chéo (cross-sell) sản phẩm bảo hiểm xe cơ giới. Kênh tiếp cận chính là telesales, đội gọi có năng lực hữu hạn, nên gọi đại trà toàn bộ danh sách tốn chi phí và gây phiền khách hàng.

Câu hỏi nghiệp vụ: **với mỗi khách hàng đang có BH sức khỏe, xác suất họ quan tâm mua BH xe là bao nhiêu**, để xếp hạng và ưu tiên gọi nhóm có xác suất cao nhất.

## 2. Phát biểu bài toán ML

| Thành phần | Mô tả |
|---|---|
| Loại bài toán | Phân lớp nhị phân, dữ liệu mất cân bằng |
| Đơn vị quan sát | 1 khách hàng BH sức khỏe |
| Biến mục tiêu | `Response`: 1 = quan tâm BH xe, 0 = không |
| Đầu ra | Điểm xác suất `P(Response=1)` để xếp hạng danh sách gọi |
| Metric chính | **F1 của lớp 1** (kèm Precision, Recall lớp 1); dùng cho `GridSearchCV(scoring='f1')` và chọn mô hình |
| Metric phụ | ROC-AUC, PR-AUC, Lift@top-k% (vd. top 10%, 20%, 30% danh sách) |

**Giả định** (cần xác nhận với giảng viên / chỉnh theo thực tế):
- [GĐ1] Metric chính là F1 lớp 1 theo đề bài: lớp dương chỉ ~12% nên accuracy gây hiểu nhầm. ROC-AUC, PR-AUC, Lift@k là metric phụ để đánh giá khả năng xếp hạng cho telesales.
- [GĐ2] Ngưỡng xác suất chọn để tối ưu F1 trên tập validation tách từ train, không cố định 0.5; Lift@k minh họa thêm kịch bản telesales chỉ gọi được 20–30% danh sách.
- [GĐ3] `test.csv` của Kaggle không có nhãn nên không dùng; chỉ dùng `train.csv`, chia hold-out phân tầng 80/20, giống hệt nhau ở cả 3 notebook.
- [GĐ4] Dữ liệu là dữ liệu công khai của một công ty bảo hiểm Ấn Độ (đơn vị tiền INR); kết luận nghiệp vụ không suy rộng trực tiếp cho thị trường Việt Nam.

## 3. Dữ liệu

Nguồn: Kaggle – [Health Insurance Cross Sell Prediction](https://www.kaggle.com/datasets/anmolkumar/health-insurance-cross-sell-prediction) (gốc từ hackathon Analytics Vidhya).

- `train.csv`: ~381 nghìn dòng, có `Response`
- `test.csv`: ~127 nghìn dòng, không có `Response`

| Cột | Ý nghĩa | Kiểu |
|---|---|---|
| `id` | Mã khách hàng | ID |
| `Gender` | Giới tính | Phân loại |
| `Age` | Tuổi | Số |
| `Driving_License` | Có bằng lái (0/1) | Nhị phân |
| `Region_Code` | Mã vùng | Phân loại (mã hóa số) |
| `Previously_Insured` | Đã có BH xe (0/1) | Nhị phân |
| `Vehicle_Age` | Tuổi xe: `< 1 Year`, `1-2 Year`, `> 2 Years` | Thứ bậc |
| `Vehicle_Damage` | Xe từng bị hư hỏng (Yes/No) | Nhị phân |
| `Annual_Premium` | Phí BH sức khỏe năm (INR) | Số |
| `Policy_Sales_Channel` | Mã kênh tiếp cận khách hàng | Phân loại (mã hóa số, nhiều giá trị) |
| `Vintage` | Số ngày gắn bó với công ty | Số |
| `Response` | Quan tâm BH xe (0/1) | Mục tiêu |

**Dữ liệu không được commit vào repo** vì giấy phép của dataset trên Kaggle chưa rõ ràng. Mỗi người tự tải về bằng script dưới đây.

## 4. Cài đặt và tải dữ liệu

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate   |   Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt

# Cần Kaggle API token: kaggle.com/settings -> API -> Create New Token,
# đặt file kaggle.json vào ~/.kaggle/ (Windows: C:\Users\<user>\.kaggle\)
python scripts/download_data.py
```

Nếu không dùng Kaggle API: tải zip thủ công từ link ở mục 3, giải nén `train.csv`, `test.csv` vào `data/raw/`, rồi chạy lại script để kiểm tra cột.

## 5. Cấu trúc thư mục

```
cross_sell/
├── data/
│   ├── raw/         # dữ liệu gốc từ Kaggle (không commit)
│   ├── interim/     # dữ liệu trung gian
│   └── processed/   # dữ liệu đã xử lý cho mô hình
├── notebooks/       # EDA, thử nghiệm (đặt tên 01_eda.ipynb, 02_baseline.ipynb, ...)
├── src/             # code tái sử dụng: config, đọc dữ liệu, feature, train, evaluate
├── scripts/         # script chạy dòng lệnh (download_data.py, ...)
├── models/          # model đã train (không commit)
├── reports/         # báo cáo, slide
│   └── figures/     # hình vẽ dùng trong báo cáo
└── requirements.txt
```

## 6. Kế hoạch thực hiện

So sánh 3 thuật toán thuộc 3 họ khác nhau, mỗi thuật toán một notebook chạy trọn luồng, cùng cách chia dữ liệu (`RANDOM_STATE = 42`):

| Notebook | Thuật toán | Vai trò |
|---|---|---|
| `01_naive_bayes.ipynb` | Naive Bayes | Baseline, mô hình xác suất |
| `02_random_forest.ipynb` | Random Forest | Họ cây, có feature importance |
| `03_mlp.ipynb` | MLP | Họ mạng nơ-ron, quan hệ phi tuyến |

Luồng chung mỗi notebook: EDA → làm sạch (cắt trần `Annual_Premium` ở p99, bỏ `id`, `Driving_License`) → tiền xử lý trong `Pipeline` (fit chỉ trên train) → `GridSearchCV` 5-fold phân tầng, `scoring='f1'` → đánh giá trên test (ma trận nhầm lẫn, P/R/F1 lớp 1, so với mốc "luôn đoán 0") → chọn ngưỡng tối ưu F1 → 2–3 nhận định nghiệp vụ cho telesales.

## 7. Thành viên

_(điền tên thành viên nhóm)_
