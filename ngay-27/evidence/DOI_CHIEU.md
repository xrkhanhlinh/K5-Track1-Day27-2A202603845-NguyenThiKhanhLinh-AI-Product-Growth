# Đối chiếu số đề và quyết định

Ngày lập bài: 14/12/2026. Dữ liệu tình huống trong repo lớp; không có dữ liệu khách hàng thật.

## Những gì Khối 2 thật sự cung cấp

Nguồn: [Khối 2 bài A](../../docs/08-khoi-2-so-thang-dau.md). Chỉ mở sau commit ngưỡng cục bộ 9059ee6; push tại thời điểm đó bị kiểm duyệt tự động chặn, không khẳng định đã push trước khi đọc.

| Số đề | Cách dùng hợp lệ | Điều không suy ra được |
|---|---|---|
| 12.000 signup; 4.080 ghi xong ngày đầu | 4.080/12.000 = 34% hoàn thành ngày đầu theo cách đếm của đề | Không phải tỷ lệ xuất D7; không tự suy L2 = 34% |
| 5,1% dùng thử → trả tiền | Chỉ ghi nhận tỷ lệ đề cho, cần định nghĩa trial và cửa sổ | Không phải conversion D35 đã định nghĩa |
| 610 người trả tiền cuối tháng | Quy mô cuối kỳ của số đề | Không phải 610 người mới mua, không phải thuê bao trả tiền đầu kỳ |
| 9.000 người miễn phí | Quy mô miễn phí tại thời điểm cuối kỳ | Không chứng minh 9.000 người được phục vụ trọn tháng |
| W1: 58%, 55%, 49% | Cùng định nghĩa “còn ghi” của đề: hai đợt đầu vùng xanh, đợt 3 vùng vàng theo mốc số 50/28 | Thiếu cỡ cohort và xác nhận xuất biên bản nên L1 chính thức XÁM; không lấy trung bình không trọng số |
| Đợt 3 W4 = 20%, W6 = 13%, W7 trống | Giảm sâu ở tuổi cohort tương ứng; W7 chưa có, không điền 0 | Không so W6 đợt 3 với W1 đợt 1; W4 không phải churn thuê bao tháng |

Đợt 3 so đợt 1 tại cùng tuổi: W1 giảm 9 điểm phần trăm (58−49), W4 giảm 17 điểm (37−20), W6 giảm 22 điểm (35−13). Đây là dấu hiệu chất lượng nguồn người dùng sau chiến dịch suy giảm, chưa chứng minh quảng cáo gây ra suy giảm vì chưa có phân rã kênh, lịch họp hay cơ cấu người dùng.

Bảng tên “số tháng đầu” có các cohort kéo tới W7; xem đây là ảnh chụp được đề cung cấp, không tự gán tất cả signup cùng một tháng hay tạo ngày phát sinh cho các đợt.

## Kinh tế đơn vị và rủi ro

- Theo Khối 1: margin trực tiếp 71.000đ/tháng, hoàn vốn 5,915493 tháng; chỉ dư 1.000đ AI/người/tháng trước ngưỡng sáu tháng.
- Nhóm nặng: kế hoạch margin 14.000đ, hoàn vốn 30 tháng. Đây là rủi ro thiết kế gói, không phải đo chi phí tháng đầu.
- Không bình quân lại chi phí = 90%×28.000 + 10%×85.000: 28.000đ đã là trung bình toàn bộ người trả tiền, nên làm vậy sẽ đếm sai.
- Kịch bản nhạy cảm, KHÔNG phải actual: giả định mọi 610 thuê bao và 9.000 người miễn phí được phục vụ đủ tháng với đơn giá Khối 1. Doanh thu = 610×99.000 = 60.390.000đ; AI trả tiền = 17.080.000đ; AI miễn phí = 22.500.000đ; còn 20.810.000đ trước phí khác.
- Cũng trong giả định này, phần đóng góp sau trợ cấp/người trả tiền = 20.810.000/610 ≈ 34.114,754đ; dùng phân số đầy đủ, 420.000×610/20.810.000 ≈ 12,311389 tháng. Đây chỉ là stress test phân bổ theo stock cuối kỳ, không phải CAC/payback cohort thực đo; không dùng để tô lại G2 hoặc kích hoạt Luật 5.
- Nếu nhóm nặng tăng ba lần chi phí, kịch bản 85.000×3 = 255.000đ/người/tháng, margin = −156.000đ: O2 phải bắt trước khi nhìn lãi toàn công ty.

## Luật nào đủ điều kiện?

| Luật | Đối chiếu | Kết luận tại phiên đọc |
|---|---|---|
| 1 · L1 | Proxy W1 thấp nhất 49% >28%, không có hai cohort đỏ | Chưa kích hoạt; thêm thiếu xác nhận định nghĩa và mẫu |
| 2 · O2 | 85.000đ là kế hoạch Khối 1; không có chi phí kỳ thực hay cỡ nhóm top 10% | Ưu tiên xác minh vì rủi ro lớn, chưa kích hoạt |
| 3 · O1 | Không có hai cửa sổ tuần chi phí thực | Chưa kích hoạt |
| 4 · G1 | Không có hai kỳ churn hay mẫu số thuê bao đầu kỳ | Chưa kích hoạt |
| 5 · G2 | Kịch bản trực tiếp Khối 1 là 5,915493 ≤6, không có actual đủ điều kiện | Chưa kích hoạt; kịch bản 12,311389 không thay actual |

Không thể kết luận trung thực một luật đã đủ kích hoạt chỉ từ Khối 2 hiện có. Hành động ngay là hoàn thiện phép đo và rà thiết kế gói nặng; đây là công việc xác minh, không giả ghi một luật đã chạy.

## Bằng chứng cổng tương lai

Bằng chứng yêu cầu tại cổng được mô tả trong dashboard; các bảng log, phỏng vấn và kết quả chất lượng chưa tồn tại trong tình huống. Không tạo log giả để làm bằng chứng. Mọi deadline là kế hoạch tính từ ngày 0 giả định, không cam kết đã đo.

## Đối chiếu rubric

- Một mô hình B2C, bảy chỉ số: hai leading, ba operating, hai lagging; định nghĩa và loại trừ trong CSV.
- Bốn ngưỡng TỰ TÍNH, một tham chiếu NGÀNH và hai baseline TỰ ĐO đang chờ; ngưỡng khóa trước màu.
- Năm luật, bốn luật ngừng, guardrail có mức; tách đủ điều kiện với đỏ trên một proxy.
- Cổng học ngày 30, mỗi cổng một chỉ số, kill criteria có số/ngày.
- Thiếu deck nên chưa xác nhận danh mục bộ chỉ số đúng từng dòng slide; không tuyên bố chắc điểm tối đa.
