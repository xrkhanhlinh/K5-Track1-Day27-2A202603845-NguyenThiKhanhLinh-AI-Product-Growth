# Kế hoạch bổ sung dữ liệu và xác minh bài

Đây là kế hoạch triển khai phép đo, không phải kết quả đã thu. Không thêm người dùng giả, log giả hoặc lời phỏng vấn giả để thay các ô XÁM. Ngày 0 giả định 14/12/2026; thời điểm tính theo Asia/Bangkok.

## Hợp đồng dữ liệu

Mẫu CSV trong thư mục [templates](templates/) chỉ có dòng tiêu đề, không có dữ liệu cá nhân. Vai trò là phân công giả định của bài lab, chưa phải người thật đã nhận việc.

| Nguồn | Trường bắt buộc và quy tắc | Dùng cho | Chủ trì |
|---|---|---|---|
| users.csv | user_id giả danh duy nhất, signup_at ISO 8601 có múi giờ, is_internal/is_bot, initial_plan, acquisition_channel | Mẫu số cohort L1/L2/O3; loại người không hợp lệ trước khi tính | PM |
| events.csv | event_id duy nhất, user_id, meeting_id, occurred_at, event_name, status, is_demo; log riêng processed và exported | Tử số việc thật, tuổi cohort; một event xuất thành công không được suy từ chỉ mở app | Kỹ sư sản phẩm |
| ai_usage.csv | usage_id, user_id, meeting_id, occurred_at, processing_minutes, cost_vnd, status; cả lỗi/retry vẫn mang chi phí | O1/O2, xếp top 10% theo phút, đối soát hóa đơn | Kỹ sư AI |
| subscriptions.csv | subscription_id, user_id, paid_from, paid_until, grace_until; một dòng một khoảng quyền thuê bao, không ghi đè lịch sử | Thành viên-ngày O1/O2, thuê bao đầu/cuối kỳ G1 | Finance |
| payments.csv | payment_id, subscription_id, user_id, paid_at, net_revenue_vnd, refunded_vnd, payment_status | O3 D35, ARPU, doanh thu; không suy người mua mới từ stock cuối kỳ | Finance |
| acquisition_costs.csv | period_start/end, channel, ad_cost_vnd, new_payers, free_ai_allocated_vnd, payment_fees_vnd, support_cost_vnd | G2 trực tiếp và bản nhạy cảm chi phí đầy đủ; tránh trộn CAC signup với CAC payer | Growth + Finance |
| quality_reviews.csv | review_id, anonymized_meeting_id, model_version, reviewer_role, reviewed_at, passed, failure_reason | Guardrail; cùng tập cố định 30 cuộc họp, chưa có cuộc nào trong repo | PM |

Tất cả thời điểm quy đổi cùng múi giờ; dùng khoảng đóng trái/mở phải. Mẫu số bằng 0 ghi thiếu dữ liệu, không điền 0%. Ngày nằm trong tương lai bị loại khỏi kỳ đã đóng. Dữ liệu đã ẩn danh mới được phép chia sẻ; các mẫu không yêu cầu audio, tên thật, số điện thoại hoặc nội dung họp.

## Cách tái tính các ô XÁM

1. L1: lấy signup hợp lệ của một cohort tuần đã đủ 14 ngày; đếm distinct user có meeting_processed thành công và summary_exported thành công cho cuộc họp không demo trong [signup+7 ngày, signup+14 ngày). Đối chiếu xem “còn ghi biên bản” trong đề có đúng event này không. Chưa khớp thì giữ XÁM, không đổi định nghĩa để lấy 49%.
2. L2: cùng mẫu signup nhưng đủ bảy ngày; đếm user xuất biên bản đầu tiên trong [signup, signup+7 ngày). Không dùng 34% hoàn thành ngày đầu làm D7.
3. O1: ghép log AI với khoảng thuê bao hợp lệ tại thời điểm phát sinh; cộng cả lỗi/retry, chia tổng paid-user-days rồi nhân 30. Hai cửa sổ bảy ngày phải tách biệt và cùng nguyên tắc phân bổ.
4. O2: xếp user trả tiền theo tổng phút trong kỳ, lấy ceil(10%×N), hòa thì xếp user_id; tính chi phí/thành viên-tháng. Giữ thêm nhóm cố định để phát hiện rủi ro thay nhóm. Không cộng O2 lần nữa vào O1.
5. O3: lấy signup bắt đầu miễn phí đã đủ 35 ngày; đếm user thanh toán lần đầu thành công, không hoàn tiền, trong cửa sổ D35. Mốc dữ liệu “không hoàn tiền” chỉ theo trạng thái đã biết lúc chốt, cần ghi ngày đối soát; không bảo đảm không hoàn tiền về sau.
6. G1: thuê bao có quyền trả tiền đầu cửa sổ 30 ngày làm mẫu số; đếm số mất quyền tại cuối kỳ sau grace period. Không dùng 610 cuối tháng làm mẫu số đầu kỳ.
7. G2: tính CAC payer/(doanh thu mỗi thành viên-tháng−O1); ghi rõ phần phí/trợ cấp còn thiếu. Nếu margin không dương thì không có hoàn vốn hữu hạn. Một tháng chưa đủ khẳng định payback cohort đã quan sát.

## Lịch và đầu ra

Hai cohort mới: [14/12,21/12) và [21/12,28/12). Để cả người đăng ký cuối cohort được theo dõi đủ, chốt vào ngày kế tiếp sau ngày cuối cùng đủ tuổi.

| Mốc | Đầu ra kiểm được | Điều kiện hoàn thành |
|---|---|---|
| 21/12/2026 | Schema và bản thử đối soát event/thuê bao/AI | Khóa event_id, user_id, múi giờ; kiểm loại demo và retry |
| 28/12/2026 | Biên bản xác nhận định nghĩa nguồn và hai tuần log chi phí | Có mapping “ghi”/“xuất”; chưa khẳng định hai cohort L2 đã đầy đủ |
| 04/01/2027 | Hai cohort L2 đủ bảy ngày | Có tử số, mẫu số và phân rã theo kênh; công bố baseline |
| 11/01/2027 | Hai cohort L1 đủ 14 ngày | Có tử số, mẫu số và kiểm nhịp dùng tuần |
| 13/01/2027 | Cổng 30, kỳ chi phí và churn 30 ngày đầu | C30 đạt ít nhất hai cohort hợp lệ; O2 có nhóm đủ cỡ hoặc ghi thiếu |
| 01/02/2027 | Hai cohort O3 đủ 35 ngày | Không trộn trial conversion tổng hợp với cohort miễn phí D35 |
| 12/02/2027 | Cổng 60, kỳ churn thứ hai | So điều kiện luật bằng hai cửa sổ không chồng lấn |
| 14/03/2027 | Cổng 90 | Có sổ CAC và AI; quyết theo gate, không FIX lặp cùng vấn đề |

## Phần cần tài liệu gốc

- Deck Day 27: lấy từ LMS hoặc TA theo docs/01; không có trong cây file repo lớp khi kiểm qua GitHub API. Khi có, đối chiếu từng dòng bộ B2C, nguồn/ngày của benchmark; không sửa ngưỡng tháng đầu để làm đèn xanh. Nếu đổi giả thuyết, mở phiên bản cho kỳ tiếp theo.
- Lớp: hiện ghi K5 · Track 1 theo tên repo; nếu LMS có mã lớp chi tiết thì cập nhật từ thông tin người học, không suy từ mã học viên.
- Người học đọc lại bài và kiểm tay: chưa có bằng chứng thực hiện; AI không ký xác nhận thay.
- Nộp LMS: push GitHub không tự tạo bài Lab Submission; cần dán link repo vào đúng bài ngày 27.
