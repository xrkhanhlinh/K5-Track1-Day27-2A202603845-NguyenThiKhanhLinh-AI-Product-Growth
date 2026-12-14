# Nhật ký hỗ trợ AI

Ngày thực hiện: 14/12/2026. Công cụ: Codex và công cụ duyệt web. Người dùng yêu cầu đọc yêu cầu, sau đó “làm toàn bộ dự án”; AI chọn đề A và soạn toàn bộ bản bài làm. Không khai rằng người dùng đã tự viết trước, bấm máy tính hoặc chấp nhận từng giả định. Người dùng cần tự đọc, đối chiếu deck và kiểm tay trước khi nộp; nội dung dưới đây mô tả công việc AI đã thực hiện.

| Việc | AI hay bạn? | Kiểm lại thế nào |
|---|---|---|
| Đọc đề, rubric và hiện trạng | AI đọc; người dùng giao phạm vi | Chạy check_setup.py và kiem_nop_bai.py; ban đầu môi trường đạt, bài còn 21 lỗi thiếu nội dung. |
| Chọn A và phân loại B2C | AI chọn theo tình huống có sẵn | Đối chiếu ai trả tiền, ai dùng, mặt tiếp xúc trong Khối 1; không tự đặt sản phẩm cá nhân hay dữ liệu khách thật. |
| Thông tin học viên | AI lấy từ tên repo; người dùng chưa xác nhận lại | Nguyễn Thị Khánh Linh, 2A202603845, lớp ghi K5 · Track 1 theo tên repo; không lấy email Git vào bài. |
| Viết bảy thẻ đèn | AI soạn và tự phản biện | Hai leading, ba operating, hai lagging; rà mẫu số, tuổi cohort, not_counted và predicts; người dùng chưa kiểm tay. |
| Nguồn benchmark | AI tra nguồn Mixpanel chính thức | Kiểm tra ngày 14/12/2026; neo lịch sử W1 50%/28% có link nguồn; từ chối gọi đây là benchmark riêng của app AI hoặc số trong deck chưa có. |
| Tính ngưỡng | AI suy và chạy lại bằng Python fractions.Fraction | Margin 71.000đ; trần AI 29.000đ; churn 1/21 và 1/18; payback 420/71 tháng; không ghi đây là kiểm bằng máy tính của người dùng. |
| Gợi ý bị loại: tính LTV trên doanh thu | AI tự loại trong vòng rà soát | Phải dùng lãi đóng góp sau AI; dùng 99.000đ trực tiếp sẽ đánh giá quá cao LTV. |
| Gợi ý bị loại: cho mọi chỉ số ngưỡng tròn | AI tự loại | L2/O3 chưa có baseline nên giữ “chưa có mốc”; không bịa tỷ lệ kích hoạt hay conversion theo deck. |
| Gợi ý bị loại: tính lại trung bình bằng 90%×28.000+10%×85.000 | AI tự loại | 28.000đ là bình quân đã gồm nhóm nặng, cộng lại sẽ sai cấu trúc trọng số. |
| Khóa ngưỡng và luật | AI viết trước khi đọc Khối 2; tạo commit cục bộ 9059ee6 | Git lưu thresholds, metrics, model và năm luật trước dashboard có màu; không sửa ngưỡng sau khi đọc số. |
| Push trước Khối 2 | AI thử push; hệ thống tự động từ chối | Lý do: chưa được xác nhận công khai dữ liệu lên GitHub. Chỉ có commit cục bộ trước đọc; không tuyên bố đã push. Chờ người dùng phê duyệt sau khi bản cuối đã kiểm. |
| Đọc và đối chiếu Khối 2 | AI đọc sau commit cục bộ | Giữ W1 58/55/49, D0 34%, conversion 5,1% đúng nguồn; từ chối dùng 34% làm D7, 610 cuối kỳ làm mẫu số churn, hoặc 5,1% làm D35. |
| Gợi ý bị loại: nới định nghĩa để dashboard có màu | AI tự loại sau khi xem dữ liệu | Khối 2 nói “ghi”, thẻ L1 yêu cầu xuất biên bản; giữ định nghĩa trước commit và XÁM đến khi xác nhận mapping, chỉ chú thích proxy thuộc vùng vàng. |
| Red-team năm luật | AI tự phản biện, không có người phản biện độc lập | Rà false positive do lịch nghỉ/import, false negative do phí khác, nguy cơ đổi cohort và khả năng làm trong bảy ngày; giữ cửa sổ và cỡ mẫu. |
| Gợi ý bị loại: tuyên bố Luật 2 đã kích hoạt từ 85.000đ | AI tự loại | 85.000đ là số kế hoạch Khối 1, thiếu log kỳ tháng đầu và cỡ nhóm; chỉ ưu tiên xác minh, không khẳng định luật đã chạy. |
| Stress test người miễn phí | AI tính và phân loại giả định | 610/9.000 là stock cuối kỳ; giả định phục vụ cả tháng chỉ cho kịch bản 20.810.000đ và payback 12,311389 tháng, không dùng tô màu actual. |
| Cổng và bằng chứng | AI đặt lịch giả định từ 14/12/2026 | Python kiểm ngày +30/+60/+90; không dựng log, phỏng vấn hay kiểm chất lượng giả; cổng 30 là học, mỗi cổng một chỉ số. |
| Kiểm cuối | AI chạy script repo và kiểm số độc lập | Kết quả ghi trong README; script chỉ kiểm hình thức, không xác nhận người dùng đã hiểu hay coach sẽ cho điểm. |
| Xuất bản PDF một trang | AI dùng kỹ năng PDF, reportlab và pypdfium2 | Xuất từ Markdown, render và xem toàn trang; đúng một trang A3 ngang, giữ sáu ô XÁM và cảnh báo G2 là kịch bản; không tạo thêm số quan sát. |
| Bổ sung theo yêu cầu sau cùng | Người dùng yêu cầu bổ sung, đối chiếu SUBMISSION rồi push main; AI thực hiện | Thêm bảng kiểm yêu cầu, danh mục B2C, hợp đồng dữ liệu và bảy mẫu CSV chỉ có tiêu đề; không coi đây là số đã đo hoặc deck đã đối chiếu. |
| Đính chính lịch thu số | AI phát hiện khi rà độ tuổi cohort | Hai cohort 14–20/12 và 21–27/12 cần tới 04/01 để đủ D7, 11/01 để đủ D14; sửa các lịch liên quan, giữ nguyên định nghĩa, mức xanh/vàng/đỏ và màu tháng đầu. |
| Xác minh đích công khai và nhánh | AI đọc GitHub API không đăng nhập và fetch origin/main | API trả private=false, default_branch=main; repo đề có 26 mục trong cây file, không có deck/slide đính kèm; bản remote không có thay đổi mới so với gốc. |

## Giới hạn trung thực

Deck Day 27 chưa có trong repo, nên chưa đối chiếu đủ bộ chỉ số trong slide. Dữ liệu Khối 2 không đủ xác nhận nhiều thẻ đèn và điều kiện luật; các ô XÁM là có chủ đích. Chính sách nhóm nặng tự hoàn vốn và mức xanh LTV/CAC 3,5 là giả định AI đề xuất, chưa có xác nhận riêng của người dùng.

Ngưỡng đã khóa không được chỉnh theo số tháng đầu. Đọc số sau commit cục bộ nhưng trước push là sai khác với quy trình lý tưởng do kiểm duyệt chặn; ghi nhận rõ thay vì che giấu hay dựng lịch sử.

Ở lượt sau, người dùng đã cho phép rõ push main. Việc push hiện tại chỉ đưa lịch sử có thật lên remote, không biến lần đọc Khối 2 trước push thành đã đúng quy trình. Đính chính ngày baseline không sửa các khoảng màu trong bảng ngưỡng.
