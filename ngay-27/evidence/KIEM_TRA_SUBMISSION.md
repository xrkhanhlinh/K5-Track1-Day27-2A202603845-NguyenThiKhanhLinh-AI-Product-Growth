# Đối chiếu SUBMISSION và rubric trước khi push

Nguồn yêu cầu: [SUBMISSION.md](../../SUBMISSION.md), [RUBRIC.md](../../RUBRIC.md), [CHECKPOINTS.md](../../CHECKPOINTS.md). Rà ngày 14/12/2026. Không thay đổi tài liệu đề hay script chấm để làm bài vượt kiểm tra.

## Yêu cầu nộp

| Yêu cầu | Bằng chứng / kết quả |
|---|---|
| Repo riêng, tên đúng mẫu, Public | Repo xrkhanhlinh/K5-Track1-Day27-2A202603845-NguyenThiKhanhLinh-AI-Product-Growth; GitHub API không dùng đăng nhập trả private=false, default_branch=main |
| Làm trên main, không PR vào repo đề | Nhánh cục bộ main, origin là repo cá nhân; không tạo PR |
| README mục 1 và 2 | Đủ họ tên, mã học viên, lớp/track, đề A và ba dòng trả lời sếp; chưa có mã lớp chi tiết ngoài tên repo |
| Đủ sáu file đúng thư mục | 1-model.md, 2-metrics.csv, 3-thresholds.md, 4-rules.md, 5-dashboard.md, AI_SUPPORT_LOG.md trong ngay-27 |
| CSV UTF-8, không thay bằng Sheets/XLSX/ảnh | File CSV có bảy dòng dữ liệu và đúng 11 cột theo đề; được tạo trực tiếp, không khai giả là đã export từ Google Sheets |
| Commit ngưỡng trước dashboard có màu | 9059ee6 chứa ngưỡng; c604dbf chứa dashboard có màu sau đó; không sửa lịch sử |
| Push ngưỡng trước khi mở Khối 2 | Chưa đáp ứng tại thời điểm đọc: push ban đầu bị kiểm duyệt chặn, đã khai trong AI log. Push hiện tại không sửa được sự kiện lịch sử này |
| Kiểm môi trường, tóm tắt và bài nộp | Chạy check_setup.py, scripts/tom_tat.py và scripts/kiem_nop_bai.py; [bản ghi kiểm cuối](KET_QUA_KIEM_TRA.txt) |
| Dashboard một trang | PDF A3 ngang tại output/pdf/keeply-operating-dashboard.pdf, giữ đủ chỉ số/luật/guardrail/cổng/chưa đo; không thay Markdown bắt buộc |
| An toàn repo Public | Chỉ số tình huống của lớp và mẫu CSV rỗng; không có audio, tên khách hàng, số điện thoại hay log người thật; thư viện/tmp bị Git bỏ qua |
| Push bản cuối lên main | Người dùng đã yêu cầu rõ “bổ sung nội dung thiếu, đối chiếu submission rồi push lên main”; thực hiện sau kiểm cuối, xác nhận hash từ xa trong phản hồi |
| Dán link vào Lab Submission LMS trước 23:59 ngày học | Chưa thực hiện; không có phiên LMS hoặc thời điểm buổi học được xác nhận, không tuyên bố đã nộp hay đúng hạn |

## Tự soi chín câu của rubric

| # | Kết quả và giới hạn |
|---|---|
| 1 | B2C có đủ ai trả tiền, ai dùng và bề mặt tiếp xúc; deck chưa được cung cấp nên chưa xác nhận đủ từng dòng slide |
| 2 | 2/7 chỉ số là kết quả; không quá nửa; 2 leading + 3 operating |
| 3 | L1/L2 có id đích và độ trễ; giả thuyết dự báo chưa được kiểm định bằng nhiều kỳ |
| 4 | O1/O2 bắt chi phí AI từ log trước sổ lãi tháng; chưa có log thực nên giữ XÁM |
| 5 | Bốn ngưỡng TỰ TÍNH có số học; L1 có nguồn/ngày; L2/O3 chưa có mốc và có lịch đo; thiếu deck nên không tuyên bố chuẩn ngành của lớp |
| 6 | Commit ngưỡng trước màu được lịch sử xác nhận; bảng mức màu giữ nguyên, chỉ sửa lịch trưởng thành cohort sau khi rà kế hoạch |
| 7 | Năm luật đủ vế, bốn luật ngừng, guardrail có số; hành động cụ thể, không kết thúc bằng “xem xét lại” |
| 8 | Mỗi cổng một chỉ số gác cổng; ngày 30 là học; bằng chứng được mô tả như đầu ra tương lai, không tạo kết quả giả |
| 9 | Sáu chỉ số XÁM có cần gì/khi nào, cộng mục G2 đầy đủ; chưa có luật nào đủ bằng chứng kích hoạt, Luật 2 chỉ ưu tiên xác minh |

## Giới hạn không thể tự điền thành dữ kiện

Deck, mã lớp chi tiết, xác nhận người học đã kiểm tay và dữ liệu vận hành không có trong đề đều không được bịa. [Kế hoạch bổ sung](KE_HOACH_BO_SUNG.md) và các mẫu CSV cho phép thu đúng số sau này. Kết quả script 0 lỗi/0 cảnh báo chỉ xác nhận hình thức, không bảo đảm điểm hay đủ bằng chứng kích hoạt luật.
