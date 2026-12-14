# Trạm 1 · Chốt mô hình và lấy bộ chỉ số

## Ba câu hỏi

- Ai trả tiền: Cá nhân tự thanh toán gói Keeply 99.000đ/tháng; nguồn: Khối 1 bài A.
- Ai dùng: Chính cá nhân đó dùng AI để ghi và xuất biên bản họp; người miễn phí có ba cuộc họp mỗi tháng.
- Chạm người dùng cuối: Không có trung gian; Keeply tiếp cận trực tiếp qua app, sự kiện tạo biên bản và thanh toán.

## Câu chốt loại

- Loại: B2C
- Câu chốt: Keeply là B2C vì cá nhân tự trả tiền, trực tiếp dùng biên bản họp và tương tác với Keeply qua app, không qua doanh nghiệp mua ghế hay đối tác phân phối.

## Bộ chỉ số của mô hình: đo được hay chưa

Đóng vai đội vận hành, không khẳng định có hệ thống thật. Deck Day 27 chưa được cung cấp: bảng dưới là bộ B2C dựng cho bài A, chưa thể xác nhận trùng đủ từng dòng trong slide lớp. Số Khối 1 là số đề, không phải TỰ ĐO.

| Chỉ số | Trạng thái | Số nằm ở đâu / cần gì để đo |
|---|---|---|
| L1 · Giữ chân tuần 1 bằng việc thật | Chưa đo được, làm được trong 2 tuần | Cần cohort signup và sự kiện xuất biên bản; kiểm tra Khối 2 sau commit ngưỡng, nếu thiếu thì thu hai cohort đủ 14 ngày. |
| L2 · Kích hoạt trong bảy ngày đầu | Chưa đo được, làm được trong 2 tuần | Gắn signup, meeting_processed, summary_exported; loại demo, nhân viên và bot. |
| O1 · Chi phí AI/người trả tiền | Đo được hôm nay | Khối 1: 28.000đ/tháng; số tháng đầu cần log phân bổ và thuê bao. |
| O2 · Chi phí AI nhóm 10% dùng nặng | Đo được hôm nay | Khối 1: 85.000đ/người/tháng; cần tổng phút và chi phí theo user. |
| O3 · Chuyển miễn phí sang trả tiền D35 | Chưa đo được, làm được trong 2 tuần | Gắn sự kiện trong hai tuần; kết quả hai cohort đủ 35 ngày chỉ có từ 01/02/2027, chưa đo hoàn chỉnh trong hai tuần. |
| G1 · Churn thuê bao tháng | Chưa đo được, làm được trong 2 tuần | Cần ledger của cửa sổ 30 ngày đã đóng; tách mất thanh toán và hủy tự nguyện. |
| G2 · Hoàn vốn CAC trực tiếp | Đo được hôm nay | Khối 1: 420.000/(99.000−28.000) ≈ 5,9155 tháng; mô hình tĩnh chưa gồm phí khác và trợ cấp miễn phí. |
| LTV/CAC theo lãi đóng góp | Chưa biết cách đo | Chưa có nhiều kỳ gia hạn; margin/churn chỉ là mô hình churn cố định, không phải LTV quan sát. |
| CAC đầy đủ theo kênh | Chưa đo được, làm được trong 2 tuần | Cần chi tiêu quảng cáo, nguồn chuyển đổi, chi phí phục vụ người miễn phí; không lấy signup làm người mua. |
| Lãi đóng góp sau mọi chi phí biến đổi | Chưa đo được, làm được trong 2 tuần | Cần phí thanh toán, lưu trữ, hỗ trợ và phân bổ miễn phí; không gọi doanh thu trừ AI là lợi nhuận ròng. |
| Nhịp dùng tự nhiên | Chưa đo được, làm được trong 2 tuần | Giả thuyết tuần do lịch họp; kiểm tra khoảng cách giữa hai lần xuất biên bản và phỏng vấn người dùng. |

## Phạm vi và chuỗi dự báo

Một việc thật là cuộc họp không phải demo đã xử lý thành công và được chủ tài khoản xuất biên bản; mỗi user tính một lần trong mỗi tử số. Nhịp tuần là giả thuyết; phân tích riêng người chỉ họp theo tháng.

L2 → L1 (trễ 1–2 tuần) → G1 (trễ 3–4 tuần). O1/O2 → G2 (trễ 1–4 tuần trước chốt sổ). O3 → G2 (trễ 4–8 tuần, qua CAC người mua). Đây là giả thuyết dự báo cần kiểm lại sau hai chu kỳ.
