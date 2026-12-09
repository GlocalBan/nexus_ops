# Nexus Ops

Lab Python 3.12+ trên Windows về cấu hình từ môi trường, mô hình đơn hàng,
cách ly tenant và đảo ngược phụ thuộc.

## Cài đặt và kiểm tra

```powershell
uv sync --python 3.12
uv run ruff check .
uv run ruff format --check .
uv run mypy --strict src
uv run pytest -v tests
```

Nạp các giá trị mẫu vào PowerShell khi thử cấu hình thủ công.

```powershell
$env:DATABASE_URL = 'sqlite:///nexus_ops.example.db'
$env:LLM_API_KEY = 'dummy-local-key'
$env:MAX_RETRIES = '3'
```

## Stage 1

- [ ] Yêu cầu đủ ba biến môi trường. Kiểm tra `MAX_RETRIES` là số nguyên
  không âm. Xác nhận log JSON che khóa API.
- [ ] Kiểm tra chuyển trạng thái từ chờ sang đã trả tiền hoặc đã hủy và từ
  đã trả tiền sang hoàn tất. Báo `DomainStateError` khi chuyển sai quy tắc.
- [ ] Lưu và truy vấn theo cả tenant lẫn mã đơn. Thử hai tenant dùng cùng mã đơn
  và sửa danh sách thẻ của một đơn.
- [ ] Xác nhận service hoạt động với một repository giả qua protocol.
- [ ] Tái hiện lỗi dữ liệu từ lần gọi trước xuất hiện trong bài Break-Fix.
- [ ] Chạy lại toàn bộ kiểm tra và ghi bài học vào
  [nhật ký lỗi và ADR](docs/error-adr-log.md).

## Nhắc Socratic Tutor mỗi ngày

- « Đọc traceback này, giải thích khái niệm và hỏi mình hai câu gợi mở. »
- « Mình đã thử cách này một lần. Chỉ giúp mình tìm chữ ký API cần đọc. »
- « Mình đã thử hai cách độc lập, đây là kết quả. Giúp mình phân tích cách sửa. »
- « Các test đã xanh. Review diff và hỏi mình hai câu bảo vệ thiết kế. »

## Git-Ship

Yêu cầu Git-Ship rõ phạm vi. Duyệt tương tác trước khi commit và trước khi push.
Chạy lại các lệnh kiểm tra ở trên trước khi commit. Ví dụ khi chỉ sửa README,
stage đúng tệp đó.

```powershell
git status -s
git check-ignore -- .env
git add -- README.md
git diff --cached --stat
git commit -m "docs: update lab guide"
git remote -v
git push -u origin main
```

Commit tính năng cần toàn bộ test xanh. Mốc khởi tạo lab được giữ các lỗi
bài tập dự kiến. Dùng tên nhánh hiện tại khi push một nhánh khác.
