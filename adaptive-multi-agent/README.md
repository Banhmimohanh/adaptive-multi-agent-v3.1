# Adaptive Multi-Agent V3.2 — OpenCode + optional OMO

Một skill tổng hợp 35 module: điều phối phân cấp, đổi model theo vai trò, fallback, circuit breaker, lập lịch, giao tiếp, phản biện, quản lý context, bộ nhớ, ngân sách và kiểm chứng.

## Cài trên Windows

Giải nén ZIP. Sao chép **cả thư mục `adaptive-multi-agent`** vào một trong hai vị trí:

- Toàn cục: `%USERPROFILE%\.config\opencode\skills\`
- Riêng dự án: `<project>\.opencode\skills\`

Kết quả phải có `skills\adaptive-multi-agent\SKILL.md`, không lồng thêm một thư mục cùng tên. Kiểm tra `opencode --version`, mở lại OpenCode hoặc tải lại cấu hình theo phiên bản. Nếu dùng OpenCode Mobile kết nối laptop, thực hiện cài đặt trên laptop đang chạy OpenCode. Không ghi đè bản skill khác nếu chưa sao lưu.

Tài liệu chính thức: https://opencode.ai/docs/skills

## Kích hoạt

Gửi cho Main Agent:

> Load the adaptive-multi-agent skill. Inspect the installed OpenCode version, available agents, providers, models and runtime capabilities. Keep my main model locked. Prefer free workers. Use STANDARD or SWARM mode only when appropriate. Report missing capabilities and do not overwrite my existing configuration.

Các câu lệnh khác nằm ở `references/operations.md`.

## Các file

- `SKILL.md`: toàn bộ 35 module hợp nhất, bằng tiếng Anh, là điểm nạp duy nhất.
- `policy.json`: giới hạn vận hành mẫu (4 worker, depth 2, retry 2, 3 fallback routes, checkpoint 80%). Có thể sửa; đây là policy của skill, không phải schema OpenCode.
- `references/operations.md`: câu lệnh, giới hạn hỗ trợ, cách đổi model/fallback.
- `templates/task-contract.md`, `templates/worker-report.md`: giao việc và báo cáo.
- `templates/state/`: 11 mẫu state theo dự án, chỉ tạo các file cần thiết ở dự án khi dùng. AGENTS.md hiện có không bị thay thế.

## Giới hạn

Không chứa API key, không tự cài plugin, không thực thi mã hoặc thay đổi cấu hình máy khi giải nén. Không tự bổ sung scheduler, cơ chế fallback cấp HTTP, giao tiếp trực tiếp hay runtime background. Các tính năng đó cần OpenCode/plugin/tool hỗ trợ. Skill yêu cầu Main Agent kiểm tra năng lực thật và báo cáo thiếu sót. Chưa chạy thử trong môi trường OpenCode của bạn.

## Nâng cấp từ V3.0 lên V3.1

Giữ nguyên 35 module, mở rộng module 15 bằng bộ điều khiển Adaptive Reasoning Effort. `references/adaptive-reasoning.md` mô tả điểm 0–100, ánh xạ effort theo model, phản hồi chất lượng, giới hạn và cách xử lý khi runtime không hỗ trợ. `policy.json` thêm nhóm `adaptive_reasoning`; mọi giới hạn cũ giữ nguyên. Khi cập nhật bản đã chỉnh riêng, sao lưu folder và hợp nhất phần `adaptive_reasoning` vào policy hiện tại thay vì ghi đè các giá trị bạn đã đổi. Không xóa project state hoặc native agent config. Tắt bằng `adaptive_reasoning.enabled = false` để quay lại nguyên tắc reasoning V3.0 mà không tắt các module khác. Không phải một runtime controller thực thi API; cần khả năng native/plugin để đặt effort thực tế.

## Tích hợp OMO (V3.2)

Bản này giữ nguyên 35 module, policy.json và các template V3.1. Thêm adapter chỉ thị `references/omo-integration.md`, không chứa mã nguồn/plugin OMO và không tự cài đặt. Kiểm tra `opencode --version` và sao lưu cấu hình trước khi cài OMO Ultimate từ https://github.com/code-yeongyu/oh-my-openagent/blob/dev/docs/guide/installation.md . Theo hướng dẫn chính thức, dùng `bunx oh-my-openagent install` nếu bản tương thích và đã có Bun; kiểm tra bằng `bunx oh-my-openagent doctor`. Cài skill như trên rồi kích hoạt `@adaptive-multi-agent` (nếu phiên bản hỗ trợ) hoặc yêu cầu agent tải skill. Yêu cầu giữ nguyên model chính và chỉ sử dụng các model/fallback được phép. Chạy smoke tests trong adapter. Không tự động đổi cấu hình hoặc mua API. Có thể quay về V3.1 bằng cách thay lại folder skill; không xóa state dự án. Chưa kiểm thử runtime Windows/OpenCode.
