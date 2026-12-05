# Dàn trang slide BTL – Cross-sell bảo hiểm xe

- Bố cục chính gồm 3 phần:
  - Bài toán thực tế
  - Quy trình thực hiện
  - Chi tiết từng bước (Vấn đề / Phương pháp / Kết quả): Bước nào cần chi tiết theo thuật toán thì cần chi tiết cho từng thuật toán, hoặc so sánh giữa các thuật toán để dễ hiểu và dễ đối chiếu, so sánh giữa các thuật toán.

* 1 slide tiêu đề + 14 slide nội dung, khoảng 50–60 giây mỗi slide cho 10–15 phút.&#32;

- Sử dụng template trong context
- Ngôn ngữ: dễ hiểu, thân thiện, ngắn gọn.

## Mẫu slide cho phần Chi tiết từng bước

- Tiêu đề từng slide: Hiển thị theo mục lục để người nghe dễ theo dõi. Ví dụ: B2 - Khai phá dữ liệu >> Vấn đề
- Chú ý: highlight các nội dung quan trọng trong từng slide
- Thân slide có thể chia 3 khối cố định, tùy thuộc vào nội dung cần thể hiện: Vấn đề (trái, hẹp) · Phương pháp (giữa) · Kết quả (phải, rộng nhất, chứa hình hoặc số liệu).

## Slide 0 · Tiêu đề (không tính vào 14 slide)

- Tên đề tài, dòng phụ, họ tên, MSSV, lớp, GVHD, ngày.  Tôi sẽ điền vào slide sau.

## Áp dụng chung cho các slide nội dung

- Template: HUST PPT Template 2020 (Blue 16x9) trong thư mục BTL. Slide tiêu đề dùng trang bìa HUST, nội dung dùng trang có dải navy phía trên, slide cuối dùng trang “THANK YOU”.
- Tiêu đề hiển thị theo mục lục, ví dụ “B2 · Khai phá dữ liệu » Kết quả”. Ngay dưới tiêu đề là 1 câu thông điệp chính, in đậm màu đỏ HUST.
- Highlight: số liệu quan trọng in đậm, tô màu đỏ HUST hoặc đặt trong ô nền nhạt. Có thể sử dụng các chart đã có trên notebook để trình bày kết quả thực hiện cho trực quan và dễ hiểu.
- Màu cố định cho 3 thuật toán xuyên suốt: NB xám, RF navy, MLP đỏ HUST.
- Tổng cộng 1 slide bìa  + 1 slide mục lục + 15 slide nội dung + 1 slide cảm ơn.

## PHẦN 1 · BÀI TOÁN THỰC TẾ

## Slide 1 · Bài toán thực tế

- Thông điệp: **Chỉ 12% khách quan tâm, nên cần biết gọi ai trước.**
- Bối cảnh: công ty có sẵn khách BH sức khỏe, muốn bán thêm BH xe. Gọi cả danh sách thì gần 9/10 cuộc gọi không có kết quả.
- Mục tiêu: (1) dự đoán khách có quan tâm không; (2) so sánh 3 thuật toán; (3) gợi ý nhóm khách nên gọi trước.
- Hình: số lớn **12,3%** + 3 ô mục tiêu có số thứ tự.

## PHẦN 2 · QUY TRÌNH THỰC HIỆN

## Slide 2 · Quy trình thực hiện

- Thông điệp: **8 bước: B1–B3 và B5 giống nhau cho cả 3 thuật toán để so sánh công bằng; B4, B6, B7 làm riêng cho từng thuật toán.**
- Hình: sơ đồ ngang 8 ô, mỗi ô tên bước + 1 kết quả chính:
  1. Thu thập dữ liệu: 381.109 khách
  2. Khai phá dữ liệu: tìm biến quan trọng
  3. Làm sạch: còn 380.840 dòng
  4. Tiền xử lý theo thuật toán
  5. Thiết kế đánh giá: 80/20, F1
  6. Huấn luyện NB, RF, MLP
  7. Chọn ngưỡng
  8. So sánh và nhận định nghiệp vụ
- Các slide sau có thanh tiến trình nhỏ 8 bước, bước đang nói được tô đỏ.

## PHẦN 3 · CHI TIẾT TỪNG BƯỚC

## Slide 3 · B1 · Thu thập dữ liệu

- Thông điệp: **381.109 khách, 10 biến đầu vào, không thiếu dữ liệu.**
- Vấn đề: test.csv của Kaggle không có nhãn; 2 cột mã (vùng, kênh bán) lưu dạng số nhưng không phải số đo.
- Phương pháp: chỉ dùng train.csv, tự chia train/test; rà kiểu và ý nghĩa từng cột.
- Kết quả: bảng cột rút gọn + biểu đồ nhãn **87,7% / 12,3%**.

## Slide 4 · B2 · Khai phá dữ liệu

- Thông điệp: **Bảo hiểm cũ và tình trạng xe gần như quyết định khách có quan tâm hay không.**
- Vấn đề: biến nào thật sự tách được khách quan tâm?
- Phương pháp: tính tỷ lệ quan tâm theo từng nhóm, so với mức trung bình 12,3%.
- Kết quả: hình 4 biểu đồ từ 00\_eda + 3 thẻ số:
  - Đã có BH xe: **0,1%** (chưa có: 22,5%)
  - Xe từng hư hại: **23,8%** (chưa: 0,5%)
  - Xe > 2 năm **29,4%**; tuổi 35–54 **20–22%**
- Ghi chú nhỏ: nhóm “chưa có BH xe + xe từng hư hại” chứa **97,7%** khách quan tâm.

## Slide 5 · B3 · Làm sạch dữ liệu

- Thông điệp: **4 quyết định làm sạch, áp dụng giống nhau cho cả 3 notebook.**
- Vấn đề (từ EDA): 269 dòng trùng; Driving\_License 99,8% là 1; phí bảo hiểm đuôi rất dài (max 540.165); vùng và kênh có nhiều mã hiếm.
- Phương pháp và kết quả (luồng 4 ô): bỏ dòng trùng → **380.840 dòng**; bỏ id và Driving\_License; cắt trần phí ở **P99 = 72.963**; giữ 25 vùng và 15 kênh phổ biến, còn lại gộp “Khác”.
- Ghi chú nhỏ: kiểm tra rò rỉ dữ liệu, AUC của id = 0,50 → không rò rỉ.

## Slide 6 · B4 · Tiền xử lý theo thuật toán

- Thông điệp: **Mỗi thuật toán “ăn” dữ liệu theo cách khác nhau.**
- Vấn đề: NB cần biến rời rạc, MLP cần biến cùng thang đo, cả 3 đều gặp dữ liệu lệch 88/12.
- Phương pháp và kết quả: bảng so sánh 3 cột NB · RF · MLP, 3 dòng:
  - Mã hóa: chia nhóm tuổi, phí, thời gian gắn bó · mã hóa thứ bậc · one-hot
  - Chuẩn hóa: không cần · không cần · StandardScaler
  - Xử lý lệch lớp: chỉnh ngưỡng · class\_weight = balanced · bớt mẫu lớp 0 (còn 74.696)

## Slide 7 · B5 · Thiết kế đánh giá

- Liệt kê các tiêu chí đánh giá 3 mô hình
- Thông điệp: **Đoán “không” cho tất cả vẫn đúng 87,7%, nên phải chấm bằng F1 lớp 1.**
- Vấn đề: accuracy đánh lừa khi dữ liệu lệch.
- Phương pháp: sơ đồ chia 80% train / 20% test phân tầng; GridSearchCV 5-fold chấm theo F1; tách tập validation để chọn ngưỡng; mọi bước xử lý nằm trong Pipeline.
- Kết quả: cả 3 mô hình chấm trên cùng **76.168 khách** test; báo thêm ROC-AUC, PR-AUC.

## Slide 8 · B6 · Huấn luyện » Phương pháp

- Thông điệp: **3 thuật toán từ 3 họ khác nhau, cùng quy trình chọn tham số.**
- Hình: bảng so sánh 3 cột NB · RF · MLP:
  - Ý tưởng: xác suất có điều kiện · nhiều cây bỏ phiếu · mạng nơ-ron học phi tuyến
  - Số tổ hợp thử: 36 · 8 · 8
  - Tham số chọn được: alpha 0,1 · 300 cây, sâu 20, lá ≥ 10 · 1 lớp ẩn 64 nơ-ron, alpha 0,01
  - Thời gian huấn luyện: **0,1 s · 43 s · 4,5 s**

## Slide 9 · B6 · Huấn luyện » Kết quả Naive Bayes

- Thông điệp: **Bắt được nhiều khách nhất nhưng gọi nhầm cũng nhiều nhất.**
- Khung giống hệt slide 10 và 11 để dễ đối chiếu: trái 3 số F1 / Precision / Recall, phải 1 hình diễn giải.
- Số: F1 **0,428** · Precision 0,286 · Recall **0,857**.
- Hình: ma trận nhầm lẫn: bắt 8.002/9.337 khách quan tâm, nhưng gọi nhầm 20.012 người.

## Slide 10 · B6 · Huấn luyện » Kết quả Random Forest

- Thông điệp: **Gọi trúng nhất, và cho biết biến nào quan trọng.**
- Số: F1 **0,448** · Precision **0,332** · Recall 0,689.
- Hình: độ quan trọng của biến: đã có BH xe, xe hư hại, kênh bán, tuổi dẫn đầu.

## Slide 11 · B6 · Huấn luyện » Kết quả MLP

- Thông điệp: **F1 cao nhất, huấn luyện nhanh gấp 10 lần RF.**
- Số: F1 **0,453** · Precision 0,318 · Recall 0,784.
- Hình: đường cong loss: giảm nhanh 3 epoch đầu, dừng sớm ở epoch 17 (tốt nhất epoch 6).

## Slide 12 · B7 · Chọn ngưỡng

- Thông điệp: **Đổi ngưỡng từ 0,5 sang \~0,69 tăng F1 cho RF và MLP.**
- Vấn đề: sau khi cân bằng lớp, mô hình đoán “quan tâm” quá nhiều ở ngưỡng 0,5.
- Phương pháp: thử nhiều ngưỡng trên tập validation, chọn ngưỡng có F1 cao nhất, rồi mới áp lên test.
- Kết quả: biểu đồ cột trước/sau cho 3 thuật toán: RF 0,436 → **0,448**; MLP 0,430 → **0,453**; NB gần như không đổi (0,428).

## Slide 13 · B8 · So sánh 3 mô hình

- Thông điệp: **MLP và RF ngang nhau, cả hai tốt hơn NB.**
- Hình: biểu đồ cột nhóm F1 / Precision / Recall / PR-AUC + bảng nhỏ thêm thời gian huấn luyện.
- Diễn giải: MLP hơn RF 0,005 F1, nhỏ hơn mức dao động giữa các lần CV nên coi là ngang nhau. RF gọi trúng hơn và dễ giải thích; MLP nhanh hơn.
- Ô highlight: **Đề xuất dùng Random Forest** vì ít cuộc gọi nhầm hơn và giải thích được cho kinh doanh.

## Slide 14 · B8 · Nhận định nghiệp vụ

- Thông điệp: **Gọi 30% khách điểm cao nhất là thu được 78% khách quan tâm.**
- Trái: biểu đồ cột % khách quan tâm thu được khi gọi top 10/20/30/50% theo điểm RF; top 10% trúng **38,5%**, gấp 3,1 lần gọi ngẫu nhiên.
- Phải: 4 việc nên làm:
  - Bỏ khách đã có BH xe khỏi danh sách gọi
  - Ưu tiên xe từng hư hại, xe trên 2 năm, khách 35–54 tuổi
  - Giao danh sách cho kênh 154–163 (21–32% quan tâm); kênh 152, 160 chỉ 2–3%
  - Gọi top 30% để có \~78% khách quan tâm với 30% chi phí

## Slide 15 · Kết luận và hướng mở rộng

- Thông điệp: **Mô hình giúp telesales gọi trúng gấp 3 lần so với gọi ngẫu nhiên.**
- 3 cột:
  - Kết luận: cả 3 mô hình vượt xa đoán “không” cho tất cả; MLP ≈ RF > NB; chọn ngưỡng tăng F1 thêm 0,01–0,02.
  - Hạn chế: precision chỉ \~0,33 vì dữ liệu thiếu thông tin về xe, thu nhập; dữ liệu Kaggle không có yếu tố thời gian.
  - Hướng mở rộng: thử gradient boosting; tối ưu theo lợi nhuận thay vì F1; thử nghiệm A/B với telesales.
- Dòng nguồn nhỏ: Kaggle dataset, scikit-learn, github.com/daisyngocha/cross\_sell.

## Slide cuối · Cảm ơn

- Trang “THANK YOU” của template HUST, không tính vào 15 slide nội dung.
