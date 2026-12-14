# Trạm 5 · Operating Dashboard

- Sản phẩm: Keeply · Bài A · số tình huống giả định của đề, không phải khách hàng thật
- Loại: B2C
- Cập nhật: 14/12/2026 · ngày lập bài, không gán ngày lịch cho các cohort của đề
- ĐÈN BẬT TRƯỚC: L1 · giữ chân tuần 1 bằng việc thật · hiện chưa đủ event; proxy W1 mới nhất 49% · XÁM

## Chỉ số

| Tầng | id | Chỉ số | Hiện | Xanh / Vàng / Đỏ | Nguồn | Báo trước cho | Màu |
|---|---|---|---|---|---|---|---|
| BÁO SỚM | L1 | Giữ chân W1 | Khối 2: 58% → 55% → 49%; proxy 49% là vùng vàng, nhưng thiếu xác nhận event xuất và cỡ cohort | ≥50% / 28–<50% / <28% | NGÀNH: Mixpanel; đối chiếu Khối 2 | G1 · 3–4 tuần | XÁM |
| BÁO SỚM | L2 | Kích hoạt D7 | Chưa có D7; 4.080/12.000=34% là ghi xong ngày đầu, không phải D7 xuất biên bản | chưa có mốc / chưa có mốc / chưa có mốc | TỰ ĐO · mốc 04/01/2027 | L1 · 1–2 tuần | XÁM |
| VẬN HÀNH | O1 | AI/người trả tiền | Thiếu chi phí thực tháng đầu; kế hoạch Khối 1 là 28.000đ | ≤28.000 / >28.000–29.000 / >29.000đ | TỰ TÍNH O1; Khối 1 | G2 · 1–4 tuần | XÁM |
| VẬN HÀNH | O2 | AI nhóm nặng | Thiếu log tháng đầu; kế hoạch Khối 1 là 85.000đ, vượt trần 29.000đ | ≤28.000 / >28.000–29.000 / >29.000đ | TỰ TÍNH O2; Khối 1 | O1/G2 · 1–4 tuần | XÁM |
| VẬN HÀNH | O3 | Miễn phí → trả tiền D35 | Đề cho 5,1% dùng thử → trả tiền; thiếu cửa sổ, cohort và mẫu số D35 | chưa có mốc / chưa có mốc / chưa có mốc | TỰ ĐO · mốc 01/02/2027 | G2 · 4–8 tuần | XÁM |
| KẾT QUẢ | G1 | Churn tháng | Thiếu thuê bao trả tiền đầu kỳ và số mất quyền cuối kỳ; 610 cuối tháng không phải mẫu số churn | ≤1/21 / >1/21–1/18 / >1/18 | TỰ TÍNH G1 | Kết quả | XÁM |
| KẾT QUẢ | G2 | Hoàn vốn trực tiếp | Kịch bản Khối 1: 420.000/(99.000−28.000)=420/71≈5,915493 tháng; chưa phải hoàn vốn thực đo | ≤420/71 / >420/71–6 / >6 tháng | TỰ TÍNH G2; Khối 1 | Kết quả | XANH |

## 5 luật (⏹ = luật ngừng)

1. ⏹ NẾU L1 <28% TRONG 2 cohort tuần đủ 14 ngày VÀ mỗi cohort ≥100 signup, log đầy đủ THÌ đóng băng tăng quảng cáo bảy ngày, tìm điểm hỏng KHÔNG THÌ không đổ thêm ads hoặc tặng lượt AI để che giữ chân.
2. ⏹ NẾU O2 >29.000đ TRONG 1 kỳ 30 ngày đã đóng VÀ nhóm nặng ≥10 người đủ log THÌ dừng lượt khuyến mại cho nhóm nặng, thử định tuyến và gói theo phút KHÔNG THÌ không bán AI không giới hạn hay cắt quyền đã trả tiền.
3. ⏹ NẾU O1 >29.000đ TRONG 2 tuần liên tiếp VÀ mỗi tuần ≥100 người trả tiền, đã đối soát THÌ dừng tăng ads, sửa workflow tốn nhất KHÔNG THÌ không giảm giá hoặc tăng quota miễn phí.
4. NẾU G1 >1/18 TRONG 2 kỳ 30 ngày VÀ mỗi kỳ ≥100 thuê bao đầu kỳ THÌ gọi mười khách mất thuê bao, sửa nguyên nhân chính KHÔNG THÌ không giảm giá đại trà hoặc giấu nút hủy.
5. ⏹ NẾU G2 >6 tháng hoặc margin ≤0đ TRONG 1 kỳ 30 ngày VÀ ≥100 người trả tiền, rõ nguồn số THÌ dừng mở rộng kênh trả phí KHÔNG THÌ không dùng LTV trên doanh thu hay gọi mô hình chưa gồm trợ cấp là hoàn vốn đầy đủ.

- GUARDRAIL: Giảm O1/O2 không được làm chất lượng giảm quá 2 điểm phần trăm trên tập cố định 30 cuộc họp; tăng L2/O3 không được đẩy O1 >29.000đ; chưa có kết quả kiểm thì chưa triển khai rộng.
- LUẬT CHẠY ĐẦU TIÊN: Luật 2 là ứng viên cần xác minh trước do kế hoạch 85.000đ >29.000đ; hiện chưa luật nào đủ bằng chứng kích hoạt. W1 proxy thấp nhất 49% vẫn >28%; O2 thiếu log, cỡ nhóm và kỳ đo thực tế. Khi đủ dữ liệu đồng thời, áp dụng ưu tiên 3 → 2 → 1 → 4 → 5.

## Cổng 90 ngày

Ngày 0 giả định là 14/12/2026; bằng chứng dưới đây là đầu ra bắt buộc tại cổng, chưa tuyên bố các phép đo tương lai đã tồn tại.

| Cổng | Chỉ số | Ngưỡng | Bằng chứng | Nếu trượt |
|---|---|---|---|---|
| Ngày 30 · 13/01/2027 | C30 · số cohort đo hoàn chỉnh L1 | ≥2 cohort đủ 14 ngày; mỗi cohort ≥100 signup | Hai bảng cohort có signup/event xuất, kiểm mẫu số và bản kết luận nhịp dùng tuần | FIX: sửa tracking trong bảy ngày; chỉ một lần cho vấn đề thiếu đo |
| Ngày 60 · 12/02/2027 | L1 · giữ chân tuần 1 | ≥50% ở cohort chín mới nhất | Bảng cohort hợp lệ và truy vấn tái tính từ log ẩn danh | PIVOT: thử nhóm cá nhân có lịch họp tuần, ngừng mở rộng phân khúc đại trà |
| Ngày 90 · 14/03/2027 | G2 · hoàn vốn trực tiếp | ≤6 tháng | Sổ CAC và AI đối soát kỳ đã đóng, ghi riêng chi phí còn thiếu | KILL: dừng mua tăng trưởng cho gói hiện tại nếu không có đường hoàn vốn |

- KILL CRITERIA: Đến 14/03/2027, nếu G2 >6 tháng ở kỳ 30 ngày đã đóng với ít nhất 100 người trả tiền, dừng đầu tư mua tăng trưởng cho gói 99.000đ hiện tại.
- Quy ước thiếu bằng chứng: không được ghi GO; cổng 30 FIX một lần, cổng 60 không mở rộng, cổng 90 dừng mua tăng trưởng đến khi có số; không bịa kết quả hay gọi chưa đo là thất bại sản phẩm.

## Chưa đo được

| Chỉ số | Cần gì để đo | Khi nào có số |
|---|---|---|
| L1 | Xác nhận “còn ghi” có khớp event xuất đã khóa; số signup/tử số từng cohort; không đổi định nghĩa sau khi thấy số | 28/12/2026 · kiểm mapping; 11/01/2027 · hai cohort mới đầy đủ |
| L2 | Timestamp signup và xuất đầu tiên D7; baseline hai cohort | 04/01/2027 · hai cohort đầy đủ |
| O1 | Chi phí gồm retry theo user và số ngày thuê bao cho hai tuần | 28/12/2026 · dự báo tuần; 13/01/2027 · kỳ 30 ngày |
| O2 | Chi phí/phút theo user, nhóm top 10%, đủ kỳ và số thành viên | 13/01/2027 · kế hoạch |
| O3 | Hai cohort miễn phí đủ 35 ngày, thanh toán không hoàn tiền | 01/02/2027 · kế hoạch |
| G1 | Thuê bao đầu/cuối kỳ, grace period, hai kỳ liên tiếp | 13/01 và 12/02/2027 · kế hoạch |
| G2 đầy đủ | CAC theo kênh, phí cổng, hỗ trợ và trợ cấp miễn phí theo cohort | 13/01/2027 · bản phân bổ đầu; chưa thể khẳng định LTV từ một tháng |

Chi tiết: [CSV](2-metrics.csv) · [ngưỡng](3-thresholds.md) · [luật](4-rules.md) · [đối chiếu số](evidence/DOI_CHIEU.md) · [kế hoạch thu số](evidence/KE_HOACH_BO_SUNG.md) · [kiểm SUBMISSION](evidence/KIEM_TRA_SUBMISSION.md).
