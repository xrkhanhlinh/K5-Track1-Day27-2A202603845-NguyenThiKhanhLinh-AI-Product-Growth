# Trạm 3 · Ngưỡng

Thiết lập ngày 14/12/2026, trước khi mở Khối 2. Bài A · Keeply · B2C. Mẫu số bằng 0, số âm không hợp lệ hoặc cohort chưa đủ tuổi: XÁM.

## Đầu vào và giả định đã chốt

Nguồn: [Khối 1 bài A](../docs/02-bon-de.md): giá 99.000đ/tháng; AI trung bình người trả tiền 28.000đ/tháng; nhóm 10% dùng nặng 85.000đ/tháng; AI người miễn phí 2.500đ/tháng; CAC quảng cáo 420.000đ/người trả tiền; mục tiêu LTV/CAC ≥ 3, hoàn vốn ≤ 6 tháng.

Mô hình trực tiếp chỉ trừ AI, chưa gồm phí thanh toán, hỗ trợ, thuế, trợ cấp miễn phí. Xanh trực tiếp chưa chứng minh toàn doanh nghiệp có lãi. Chi phí còn thiếu phải thu thập, không coi bằng 0.

Chi phí tuần được dự báo về tháng 30 ngày = 30 × tổng chi phí AI bảy ngày / tổng số ngày thuê bao trả tiền trong bảy ngày. Khi có tháng đã đóng, dùng tổng chi phí/thành viên-tháng tương đương. Không nhân lại 30/7 nếu đầu vào đã là đồng/người/tháng. O2 cũng chuẩn hóa như vậy trên nhóm 10% theo tổng phút xử lý, gồm retry; theo dõi thêm nhóm cố định để tránh đổi thành viên làm đẹp số.

L1: signup đã đủ 14 ngày, có việc thật trong [ngày 7, ngày 14), chia toàn bộ signup hợp lệ cùng cohort. L2: việc thật đầu tiên trong [signup, signup+7 ngày). O3: thanh toán đầu tiên trong [signup, signup+35 ngày).

| id | Chỉ số | Xanh | Vàng | Đỏ | Nguồn | Lý do (một câu) |
|---|---|---|---|---|---|---|
| L1 | Giữ chân tuần 1 bằng việc thật | ≥ 50% | ≥ 28% và < 50% | < 28% | NGÀNH: Mixpanel 2024 Benchmarks trang 23; kiểm tra 14/12/2026; nguồn ở cuối file | Chọn neo lịch sử 50% cho xanh và 28% cho đỏ; đây là chính sách dựa trên tham chiếu đa ngành, không phải chuẩn riêng của Keeply. |
| L2 | Kích hoạt trong bảy ngày đầu | chưa có mốc | chưa có mốc | chưa có mốc | TỰ ĐO: chưa có mốc, đo 2 chu kỳ từ 14/12/2026, dự kiến có mốc ngày 04/01/2027 | Không lấy benchmark quay lại hoặc trial-to-paid gán cho xuất biên bản đầu tiên. |
| O1 | Chi phí AI/người trả tiền/tháng | ≤ 28.000đ | > 28.000đ và ≤ 29.000đ | > 29.000đ | TỰ TÍNH: xem phép tính O1; giá và CAC từ Khối 1 | Trần 29.000đ bảo vệ mục tiêu hoàn vốn sáu tháng, còn 28.000đ là kế hoạch của đề. |
| O2 | Chi phí AI nhóm 10% dùng nặng/tháng | ≤ 28.000đ | > 28.000đ và ≤ 29.000đ | > 29.000đ | TỰ TÍNH: xem phép tính O2; chính sách không bù chéo nhóm khách mua cùng CAC | Mỗi nhóm người trả tiền phải có đường hoàn vốn sáu tháng, không dùng nhóm nhẹ che chi phí nhóm nặng. |
| O3 | Chuyển miễn phí sang trả tiền D35 | chưa có mốc | chưa có mốc | chưa có mốc | TỰ ĐO: chưa có mốc, đo 2 chu kỳ cohort tuần từ 14/12/2026, dự kiến có mốc ngày 01/02/2027 | Hai cohort tuần phải đủ 35 ngày; không chia số mua tháng này cho signup tháng này. |
| G1 | Churn thuê bao tháng | ≤ 1/21 ≈ 4,761905% | > 1/21 và ≤ 1/18 ≈ 5,555556% | > 1/18 ≈ 5,555556% | TỰ TÍNH: xem phép tính G1; CAC Khối 1 và trần O1 | Đỏ là giới hạn LTV/CAC 3 ở chi phí trần; xanh đòi 3,5 để có biên an toàn được công khai. |
| G2 | Hoàn vốn CAC trực tiếp | ≤ 420/71 ≈ 5,915493 tháng | > 420/71 và ≤ 6 tháng | > 6 tháng hoặc lãi đóng góp ≤ 0 | TỰ TÍNH: xem phép tính G2; mục tiêu và số Khối 1 | Mức kế hoạch đã gần sáu tháng nên không chờ đến chín hay mười hai tháng mới dừng mở rộng. |

Dùng phân số chính xác tại biên G1/G2, không so với số làm tròn. O2 là lát cắt của O1, không cộng hai chi phí. Nếu O1 > 29.000đ thì G1 xanh vẫn chưa bảo đảm LTV/CAC; tính thêm margin thực tế mà không sửa ngưỡng khóa.

## Phép tính TỰ TÍNH

### O1

- Lãi đóng góp kế hoạch = 99.000 − 28.000 = 71.000đ/người/tháng.
- Lãi tối thiểu cho hoàn vốn = 420.000 ÷ 6 = 70.000đ/người/tháng.
- Trần AI = 99.000 − 70.000 = 29.000đ/người/tháng.
- Biên dư = 29.000 − 28.000 = 1.000đ/người/tháng.
- Ngân sách trợ cấp miễn phí trong một kỳ hoàn vốn = 6 × 71.000 − 420.000 = 6.000đ/người mua mới, nếu yếu tố khác không đổi; chưa thể kiểm chứng khi thiếu phân bổ.

### O2

- Chính sách từng nhóm hoàn vốn sáu tháng với cùng CAC: 99.000 − 420.000 ÷ 6 = 29.000đ/người/tháng.
- Lãi nhóm nặng ở Khối 1 = 99.000 − 85.000 = 14.000đ/người/tháng.
- Hoàn vốn nhóm nặng = 420.000 ÷ 14.000 = 30 tháng.
- Giá cần cho mức dùng này và hoàn vốn sáu tháng = 85.000 + 70.000 = 155.000đ/tháng trước phí khác; chỉ là đầu vào thử gói, không phải giá đã bán.

### G1

- Margin bảo thủ tại trần O1 = 99.000 − 29.000 = 70.000đ/tháng.
- Giả định churn cố định c > 0, không expansion, không chiết khấu: LTV đóng góp xấp xỉ = 70.000 ÷ c.
- Biên đỏ = 70.000 ÷ (3 × 420.000) = 1/18 ≈ 5,555556%/tháng.
- Chính sách xanh dùng LTV/CAC ≥ 3,5; mức 3,5 là biên thận trọng do bài chọn, không phải benchmark.
- Biên xanh = 70.000 ÷ (3,5 × 420.000) = 1/21 ≈ 4,761905%/tháng.
- Churn bằng 0 trong một mẫu nhỏ không chứng minh LTV vô hạn; cần nhiều kỳ gia hạn.

### G2

- Hoàn vốn kế hoạch = 420.000 ÷ (99.000 − 28.000) = 420/71 ≈ 5,915493 tháng.
- Hoàn vốn tại trần = 420.000 ÷ (99.000 − 29.000) = 6 tháng.
- Margin ≤ 0: không có hoàn vốn hữu hạn, tô ĐỎ thay vì ghi thời gian âm.
- Giữ giá/CAC Khối 1 chỉ tạo kịch bản trực tiếp theo đề, không thay số CAC đầy đủ thực đo.

## Nguồn và giới hạn

- [Khối 1 bài A](../docs/02-bon-de.md): đầu vào kinh tế của đề, không gắn TỰ ĐO.
- [Mixpanel — 2024 Benchmarks Report](https://mixpanel.com/blog/2024-mixpanel-benchmarks-report/), kiểm tra 14/12/2026; [báo cáo trang 23](https://mixpanel.com/wp-content/uploads/2024/01/2024_Benchmarks_Report.pdf?trk=public_post_comment-text#page=23): tỷ lệ giữ chân tuần 1 đa ngành giảm từ 50% xuống 28% giữa hai năm trong báo cáo. Đây là dữ liệu lịch sử 2022–2023, không mô tả thị trường 2026. Value event Keeply có thể khắt khe hơn nguồn; các mức đèn là cách áp dụng của bài, không phải mức đèn do Mixpanel ban hành. Sau hai chu kỳ kiểm lại nhịp dùng; không tô lại tháng đầu.
- Deck Day 27 chưa được cung cấp: không tuyên bố đã đối chiếu slide hay benchmark RevenueCat/ICONIQ.

## Kế hoạch đo TỰ ĐO

L2: hai cohort signup tuần 14–20/12 và 21–27/12, user_id giả danh và thời điểm xuất đầu tiên; dữ liệu đầy đủ sau khi người cuối cohort đủ bảy ngày, dự kiến 04/01/2027. O3: cùng hai cohort, theo dõi từng user đủ 35 ngày; hai cohort chín ngày 01/02/2027. PM công bố baseline, cỡ mẫu, phân rã theo kênh trước khi đặt ngưỡng cho kỳ sau. Chưa có baseline thì XÁM dù có thể tính một giá trị hiện tại.

Đính chính khi rà SUBMISSION: mốc 28/12/2026 trong bản commit đầu chỉ đủ cho kiểm tra tracking, chưa đủ hai cohort tuần hoàn chỉnh của L2. Sửa lịch thành 04/01/2027; các mức Xanh/Vàng/Đỏ, giả định kinh tế và kết quả tô màu giữ nguyên. Với L1, hai cohort này đủ 14 ngày từ 11/01/2027. Chi tiết lịch và mẫu thu dữ liệu: [kế hoạch bổ sung](evidence/KE_HOACH_BO_SUNG.md).
