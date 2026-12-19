# Đóng góp cho Adaptive Multi-Agent

## Báo lỗi hoặc đề xuất

Mở một [issue trên GitHub](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.2-omo/issues) với tiêu đề cụ thể. Khi báo lỗi, ghi phiên bản OpenCode, phiên bản skill, các bước tái hiện, kết quả mong đợi và kết quả thực tế. Nếu vấn đề liên quan đến model hoặc điều phối, cho biết khả năng nào của OpenCode đã được xác nhận. Che thông tin đăng nhập và dữ liệu riêng trong cấu hình, log, ảnh và ví dụ.

## Quy trình thay đổi

1. Fork repo và tạo nhánh riêng cho thay đổi.
2. Sửa tài liệu, mẫu hoặc quy tắc trong phạm vi liên quan. Với thay đổi hành vi, cập nhật hướng dẫn tương ứng và mô tả cách kiểm chứng.
3. Nếu thay đổi bất kỳ tệp nào trong `adaptive-multi-agent/`, tạo lại ZIP từ **gốc repo**. Chỉ để tệp dự kiến phát hành trong thư mục skill trước khi đóng gói.
4. Chạy kiểm tra bên dưới. Mở pull request nêu lý do, phạm vi, kết quả và giới hạn còn lại.

## Đóng gói và kiểm tra

Yêu cầu Python 3.12 trở lên. Tạo lại ZIP khi thư mục skill thay đổi:

```bash
python -m zipfile -c adaptive-multi-agent-v3.2-omo.zip adaptive-multi-agent
```

Kiểm tra sau khi đóng gói hoặc sau khi sửa tài liệu:

```bash
python scripts/validate_package.py
```

Script kiểm tra các tệp bắt buộc, tên và mô tả trong frontmatter, khả năng đọc JSON, cùng danh sách và nội dung tệp giữa ZIP và nguồn. Khác biệt về xuống dòng trong Markdown và JSON được bỏ qua để kiểm tra nhất quán giữa Windows và Linux. [GitHub Actions](.github/workflows/validate.yml) chạy cùng lệnh trên pull request và nhánh `main`. Khi phát hành, dùng tag khớp phiên bản ZIP; [workflow phát hành](.github/workflows/publish-package.yml) xác minh gói trước khi đẩy lên GitHub Packages.
