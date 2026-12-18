---
name: tax-inspection-defense-playbook
description: >-
  Kích hoạt khi: Doanh nghiệp nhận được Quyết định kiểm tra thuế hoặc Quyết định thanh tra thuế tại trụ sở cho các niên độ trước. Xây dựng bộ hồ sơ giải trình chuẩn chỉnh, tổ chức rà soát rủi ro trước khi đoàn thanh tra/kiểm tra thuế làm việc tại trụ sở, ứng phó các chuyên đề trọng điểm (hóa đơn rủi ro, chi phí B4, chuyển giá, doanh thu) và xử lý biên bản thanh tra. Đầu ra: Báo cáo 'Khám sức khỏe thuế' trước thanh tra (Pre-audit Health Check) theo từng niên độ.
---

# Chuẩn bị hồ sơ giải trình và bảo vệ số liệu khi thanh tra kiểm tra thuế

> **Nhóm chuyên môn:** Thuế & Kế toán Doanh nghiệp 2026 | **Repository:** `vbc-official/tax-inspection-defense-playbook`

## 1. Khi nào kích hoạt
- Doanh nghiệp nhận được Quyết định kiểm tra thuế hoặc Quyết định thanh tra thuế tại trụ sở cho các niên độ trước.
- Cần thực hiện 'Khám sức khỏe thuế' (Pre-audit Health Check) để phát hiện sai sót và tự khai bổ sung 01/KHBS trước khi có quyết định thanh tra.
- Chuẩn bị tài liệu giải trình, phản biện hợp lý các nội dung đoàn kiểm tra dự kiến xuất toán hoặc truy thu.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Luật Quản lý thuế 108/2025/QH15 quy định quyền và nghĩa vụ của người nộp thuế khi thanh tra, kiểm tra thuế và quy trình lập biên bản.
- Nghị định 125/2020/NĐ-CP về xử phạt vi phạm hành chính về thuế và hóa đơn (phạt 20% số thuế khai thiếu, 0,03%/ngày tiền chậm nộp, hoặc phạt 1-3 lần nếu trốn thuế).
- Các quy định pháp luật chuyên ngành tương ứng với niên độ thanh tra (GTGT, TNDN, TNCN, NTNN, GDLK, HĐĐT).

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Quyết định thanh tra/kiểm tra** | Phạm vi niên độ (ví dụ 2022 - 2025), sắc thuế kiểm tra, thời hạn làm việc và thành phần đoàn. |
| **Bộ hồ sơ thuế & BCTC các năm** | Toàn bộ tờ khai thuế, BCTC, sổ cái, sổ chi tiết (file mềm Excel và bản cứng đã ký đóng dấu). |
| **Hợp đồng & chứng từ gốc** | Hợp đồng kinh tế, biên bản nghiệm thu, hóa đơn đầu ra/vào, chứng từ thanh toán ngân hàng, hồ sơ lương thưởng. |
| **Báo cáo rà soát rủi ro nội bộ** | Danh sách các điểm yếu tiềm ẩn (hóa đơn nhà cung cấp bỏ trốn, chi phí tiền mặt >= 5tr/20tr, chênh lệch doanh thu). |

## 4. Quy trình thực hiện từng bước
### Bước 1: Rà soát rủi ro và tự khai bổ sung trước ngày công bố Quyết định
  - Nếu chưa có Quyết định thanh tra/kiểm tra: rà soát toàn bộ hóa đơn rủi ro, chi phí thiếu chứng từ để lập 01/KHBS tự nguyện (được miễn phạt 20% khai sai).
  - Nếu đã nhận Quyết định: chuẩn bị phòng làm việc riêng, cử đầu mối phát ngôn duy nhất (Kế toán trưởng/Giám đốc tài chính) làm việc với đoàn.

### Bước 2: Đóng gói dữ liệu sổ sách và chứng từ theo yêu cầu đoàn
  - Chuẩn bị dữ liệu file mềm (Sổ nhật ký chung, Sổ chi tiết các TK, Bảng tổng hợp công nợ, Bảng khấu hao, Bảng lương) sạch sẽ, nhất quán.
  - Sắp xếp chứng từ giấy theo tháng/quý khớp với số thứ tự bút toán; chỉ cung cấp đúng tài liệu thuộc phạm vi niên độ trong Quyết định.

### Bước 3: Chuẩn bị hồ sơ bảo vệ cho 5 chuyên đề thường bị xuất toán nhất
  - Chuyên đề 1 (Hóa đơn đầu vào của DN bỏ địa chỉ KD): chuẩn bị bộ chứng minh giao dịch thực tế (hợp đồng, phiếu nhập kho, vận chuyển, ủy nhiệm chi, hàng hóa đã bán ra/sử dụng).
  - Chuyên đề 2 (Doanh thu & Thời điểm xuất HĐ): đối chiếu 3 chiều, giải trình các khoản đặt cọc, hàng khuyến mãi hoặc nghiệm thu theo giai đoạn.
  - Chuyên đề 3 (Chi phí nhân công & B4): cung cấp đầy đủ HĐLĐ, quy chế lương thưởng, bảng chấm công, chứng từ chi trả và bảng kê B4.

### Bước 4: Đối thoại kỹ thuật và xử lý Dự thảo Biên bản kiểm tra
  - Ghi chép đầy đủ biên bản làm việc hàng ngày; yêu cầu đoàn trích dẫn rõ căn cứ pháp lý (Điều, Khoản, Nghị định/Thông tư) cho từng khoản dự kiến truy thu.
  - Nếu không đồng ý với một số nội dung trong Dự thảo Biên bản, chuẩn bị văn bản giải trình kèm bằng chứng thực tế để bảo lưu ý kiến hoặc đề nghị xem xét lại trước khi ký.

### Bước 5: Thực hiện Quyết định xử lý sau thanh tra và điều chỉnh sổ sách
  - Nộp đầy đủ tiền thuế truy thu, tiền phạt (20%) và tiền chậm nộp (0,03%/ngày) theo Quyết định xử lý vi phạm hành chính đúng hạn (hoặc làm thủ tục khiếu nại nếu có căn cứ pháp lý vững chắc).
  - Cập nhật ngay số lỗ giảm trừ (nếu có) và số thuế GTGT được khấu trừ điều chỉnh trên sổ sách và tờ khai kỳ hiện tại.

## 5. Công thức & Quy tắc kiểm soát
- Mức phạt hành vi khai sai dẫn đến thiếu số thuế phải nộp: 20% trên số thuế truy thu + Tiền chậm nộp 0,03%/ngày.
- Nguyên tắc bảo vệ hóa đơn rủi ro: Phải chứng minh giao dịch là có thật (Hợp đồng + Giao nhận/Nhập kho + Thanh toán không dùng tiền mặt + Đầu ra tương ứng) và hóa đơn lập trước thời điểm CQT thông báo DN bỏ địa chỉ kinh doanh.
- Thời hạn giữ nguyên ý kiến bảo lưu: Ghi rõ nội dung bảo lưu trực tiếp tại Biên bản kiểm tra/thanh tra trước khi ký.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Cung cấp toàn bộ dữ liệu thô chưa rà soát hoặc trả lời phỏng đoán cảm tính khi đoàn kiểm tra hỏi về các nghiệp vụ phức tạp.
- [!] Ký ngay Biên bản kiểm tra mà không đọc kỹ phần số liệu lỗ được chuyển còn lại hoặc phần giải trình bảo lưu ý kiến.
- [!] Quên hạch toán điều chỉnh sổ kế toán và bảng theo dõi chuyển lỗ sau khi nhận Quyết định xử lý sau thanh tra.

### Checklist đầu ra bắt buộc
- [ ] Báo cáo 'Khám sức khỏe thuế' trước thanh tra (Pre-audit Health Check) theo từng niên độ.
- [ ] Danh mục hồ sơ, sổ sách và file mềm chuẩn hóa sẵn sàng bàn giao theo Quyết định.
- [ ] Bộ hồ sơ chứng minh giao dịch thực tế cho các hóa đơn đầu vào/chi phí nhạy cảm.
- [ ] Văn bản giải trình phản biện dự thảo biên bản và bảng cập nhật số liệu sau Quyết định xử lý.
