# Nhật ký lỗi và quyết định kiến trúc

Ghi tình huống có thể tái hiện và dấu hiệu xác nhận bản sửa. Dùng ba dòng trong
ô ADR để ghi quyết định, lý do và đánh đổi. Tính ngày ôn sau bảy ngày.

| Ngày | Giai đoạn | Lỗi/Bẫy | Nguyên nhân gốc | Mẫu sửa | Ghi chú ADR (3 dòng) | Ngày ôn (+7d) |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-09 | Stage 1 | Các bài tập bắt đầu ở trạng thái đỏ | Khung bài tập cố ý để trống một số hành vi | Chạy riêng từng ca và ghi lại kết quả thử | Quyết định: giữ bài tập đỏ ở mốc khởi tạo.<br>Lý do: mỗi ca kiểm thử xác định hành vi cần đạt.<br>Đánh đổi: mốc khởi tạo có ca thất bại dự kiến. | 2026-12-16 |
