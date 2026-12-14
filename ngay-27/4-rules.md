# Trạm 4 · Luật xử lý

Các luật được viết trước khi mở Khối 2; dùng nguyên ngưỡng đã khóa ở 3-thresholds.md. Vai trò PM, Growth, Kỹ sư AI và Finance là phân công giả định của tình huống lab, chưa phải người thật được giao việc.

## Luật 1 · L1 ⏹

- NẾU: L1 < 28%.
- TRONG: 2 cohort signup tuần liên tiếp, từng cohort đã đủ 14 ngày.
- VÀ: Mỗi cohort có ít nhất 100 signup hợp lệ; không có sự cố thiếu event chưa đối soát.
- THÌ: Đóng băng phần tăng ngân sách quảng cáo trong bảy ngày; PM chọn mười người không quay lại để tìm điểm hỏng, sửa một bước xuất biên bản rồi kiểm trên cohort kế tiếp.
- KHÔNG THÌ: Không đổ thêm quảng cáo hoặc tặng thêm lượt AI để che việc người dùng không quay lại.

False positive: lịch nghỉ hay người dùng họp theo tháng; tách nhóm nhịp dùng trước khi áp dụng. False negative: retention cao nhờ thưởng nhưng không trả tiền; đọc O3 và G1. Chống làm đẹp: giữ nguyên toàn bộ signup hợp lệ trong mẫu số, không chỉ lấy người đã kích hoạt.

## Luật 2 · O2 ⏹

- NẾU: O2 > 29.000đ/người/tháng.
- TRONG: 1 cửa sổ 30 ngày đã đóng.
- VÀ: Nhóm 10% dùng nặng có ít nhất 10 người, mỗi người có kỳ dữ liệu đủ để chuẩn hóa; chi phí đã gồm retry và lỗi.
- THÌ: Dừng cấp thêm lượt AI khuyến mại cho nhóm dùng nặng; Kỹ sư AI bật cảnh báo ngân sách, thử định tuyến tác vụ đơn giản sang mô hình rẻ hơn trên bản sao; PM thử đề xuất gói theo phút với mười người dùng trước khi đổi giá.
- KHÔNG THÌ: Không tiếp tục bán lời hứa AI không giới hạn ở giá 99.000đ hoặc cắt quyền đã thanh toán khi chưa có phương án chuyển tiếp.

False positive: một đợt import dữ liệu lớn; xem cả nhóm cố định và lịch sử phút. False negative: nhiều người dùng vừa phải cùng tăng làm O1 xấu mà O2 chưa đổi; Luật 3 bảo vệ phần này. Chống làm đẹp: không bỏ chi phí lỗi, không thay bình quân top 10% bằng P90.

## Luật 3 · O1 ⏹

- NẾU: O1 > 29.000đ/người/tháng.
- TRONG: 2 cửa sổ bảy ngày liên tiếp, mỗi cửa sổ dự báo về tháng 30 ngày.
- VÀ: Mỗi cửa sổ có ít nhất 100 người trả tiền; log chi phí và số ngày thuê bao đã đối soát.
- THÌ: Dừng tăng ngân sách mua người trả tiền trong bảy ngày; Kỹ sư AI xếp ba workflow tốn nhất theo chi phí, tắt retry vô hạn và thử cache trên một workflow; Finance công bố lại chi phí sau bảy ngày.
- KHÔNG THÌ: Không giảm giá gói hoặc tăng quota miễn phí để kéo số người trả tiền khi mỗi người mới đang kéo dài hoàn vốn.

False positive: tuần có nhiều cuộc họp bất thường; hai tuần giảm nhiễu nhưng không thay tháng bằng hai bản chụp cùng ngày. False negative: AI thấp nhưng phí thanh toán hoặc hỗ trợ tăng; bổ sung chi phí đầy đủ ngoài G2 trực tiếp. Chống làm đẹp: chi phí thất bại vẫn vào tử số.

## Luật 4 · G1

- NẾU: G1 > 1/18 ≈ 5,555556%/tháng.
- TRONG: 2 cửa sổ 30 ngày liên tiếp đã đóng.
- VÀ: Mỗi cửa sổ có ít nhất 100 thuê bao trả tiền đầu kỳ; đã tách lỗi thanh toán khỏi hủy chủ động.
- THÌ: Gọi mười khách mất thuê bao trong bảy ngày, chia nguyên nhân lỗi thanh toán và thiếu giá trị, sửa một nguyên nhân có nhiều trường hợp nhất và thử trên cohort tiếp theo.
- KHÔNG THÌ: Không giảm giá đại trà, giấu nút hủy hoặc tính người đã mất quyền trả tiền là khách còn giữ chân.

False positive: lỗi thu tiền theo ngân hàng; phân rã nguyên nhân trước khi sửa sản phẩm. False negative: người không dùng vẫn chưa tới kỳ gia hạn; dùng L1 làm đèn sớm. Chống làm đẹp: không thêm thuê bao mới giữa kỳ vào mẫu số đầu kỳ.

## Luật 5 · G2 ⏹

- NẾU: G2 > 6 tháng hoặc lãi đóng góp trực tiếp mỗi người trả tiền ≤ 0đ.
- TRONG: 1 cửa sổ 30 ngày đã đóng.
- VÀ: Có ít nhất 100 người trả tiền trong kỳ; giá, CAC và chi phí được ghi rõ là số đề hay số thực đo.
- THÌ: Dừng mở rộng kênh quảng cáo trả phí; Finance tính mức CAC tối đa = 6 × lãi đóng góp, Growth giới hạn ngân sách ở thử nghiệm đã có sẵn và lập một thử nghiệm kênh giới thiệu trong bảy ngày.
- KHÔNG THÌ: Không lấy LTV trên doanh thu, tăng giả định thời gian giữ khách hoặc đẩy chi phí người miễn phí ra ngoài rồi gọi G2 là hoàn vốn đầy đủ.

False positive: dùng lẫn CAC của signup với CAC người mua; chỉ dùng cùng đơn vị và kỳ. False negative: G2 trực tiếp xanh trong khi trợ cấp miễn phí ăn hết biên; yêu cầu sổ phân bổ trước mọi quyết định scale. Chống làm đẹp: giữ cả phí chiến dịch thất bại trong CAC.

## Guardrail

- Khi tối ưu O1/O2 xuống, tỷ lệ biên bản đạt kiểm tra chất lượng trên tập cố định 30 cuộc họp ẩn danh không được giảm quá 2 điểm phần trăm so với phiên bản hiện tại; vượt mức thì rollback thử nghiệm. Cỡ mẫu 30 và biên 2 điểm là chính sách thử nghiệm giả định, chưa có kết quả đo.
- Khi đẩy L2/O3 lên, O1 không được vượt 29.000đ/người/tháng; tăng chuyển đổi không được coi là thắng nếu vi phạm.
- Không triển khai mô hình rẻ hơn lên toàn bộ khách trước khi có kết quả chất lượng; không đưa audio hay tên khách thật vào repo công khai.

## Ưu tiên, bằng chứng và mở lại

Chỉ số đỏ chưa đủ cửa sổ hoặc mẫu không tự động kích hoạt luật. Khi nhiều luật đồng thời đủ tại phiên đọc dữ liệu, thứ tự thực thi là Luật 3 → Luật 2 → Luật 1 → Luật 4 → Luật 5: ưu tiên chi phí toàn bộ, rồi nhóm nặng, rồi giữ chân. Đây là ưu tiên tại thời điểm ra quyết định, không suy diễn ngày kích hoạt lịch sử nếu đề không ghi.

Mỗi hành động có một chủ trì, thời hạn bảy ngày và phiếu kết quả. Mở lại phần tăng ngân sách chỉ sau hai cửa sổ tuần hoàn chỉnh đạt ngưỡng chi phí, không vi phạm guardrail và đã có phân bổ phí/miễn phí; không dùng việc sửa ngưỡng để mở lại.
