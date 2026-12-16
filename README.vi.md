# AMA — Adaptive Multi-Agent V3.1.1 Community Edition

**[Website hướng dẫn sử dụng AMA](https://banhmimohanh.github.io/adaptive-multi-agent-v3.1/)**
— hướng dẫn Việt/Anh, prompt sao chép, chọn chế độ và tính mức suy luận tương tác.

**Bản ứng viên, chưa phát hành.** Giữ nguyên 35 module V3.1 và gói ZIP lịch sử.
Xem [hướng dẫn bản Community](docs/README.md), [cài đặt/nâng cấp](docs/installation.md)
và [bằng chứng kiểm thử](docs/verification.md). Giấy phép MIT mới chỉ là
[đề xuất chờ chủ sở hữu duyệt](docs/license-proposal.md).

```sh
python scripts/build_release.py
python scripts/install_skill.py --archive dist/adaptive-multi-agent-v3.1.1.zip --project .
python scripts/doctor.py --project .
```

Nội dung bên dưới giữ lại hướng dẫn V3.1; lệnh cài không có `--archive` vẫn dùng
gói V3.1 để tương thích ngược. Skill là hướng dẫn cho agent, không tự cung cấp
runtime điều phối hay giới hạn hóa đơn API.

[English](README.md) · **Tiếng Việt** · [Wiki](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/wiki)

**Skill điều phối nhiều AI agent cho OpenCode V2.** Giúp agent chính chia việc, chọn model theo vai trò, xử lý lỗi có giới hạn và kiểm chứng kết quả trước khi bàn giao.

[![Validate package](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/actions/workflows/validate.yml)

[Tải ZIP](https://raw.githubusercontent.com/Banhmimohanh/adaptive-multi-agent-v3.1/main/adaptive-multi-agent-v3.1.zip) · [Bản phát hành](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/releases) · [Thiết kế và định hướng](docs/project-overview.md) · [Đóng góp](CONTRIBUTING.md)

## Mục tiêu dự án

Khi một nhiệm vụ cần khảo sát, triển khai và kiểm thử, giao toàn bộ cho một model có thể làm tăng thời gian, chi phí và khó đối chiếu kết quả. Skill này hướng dẫn agent chính giữ quyền tích hợp, giao việc cho agent phù hợp và kiểm tra bằng chứng trước khi báo hoàn tất.

Skill phù hợp với người dùng OpenCode đã có hoặc định cấu hình subagent cho công việc phát triển, nghiên cứu và gỡ lỗi. Việc nhỏ có thể xử lý trực tiếp; việc độc lập có thể giao song song nếu OpenCode hỗ trợ.

## Chức năng chính

| Chức năng | Cách áp dụng |
| --- | --- |
| Phân rã và giao việc | Xác định đầu ra, phụ thuộc, phạm vi tệp và tiêu chí nghiệm thu cho từng agent. |
| Chọn model theo vai trò | Đối chiếu model đã cấu hình với độ khó và quyền được cấp. Ưu tiên tuyến miễn phí hoặc chi phí thấp khi đủ khả năng. |
| Điều chỉnh độ sâu suy luận | Chấm mỗi việc theo độ khó, độ bất định, phụ thuộc, hậu quả và độ khó kiểm chứng. Chỉ ánh xạ sang mức suy luận mà model và OpenCode thực sự hỗ trợ. |
| Phục hồi lỗi có giới hạn | Lưu tiến độ, phân biệt lỗi tạm thời với lỗi xác thực hoặc hết hạn mức, rồi chọn phương án thay thế được phép. |
| Bộ nhớ và kiểm chứng | Có mẫu theo dõi nhiệm vụ, quyết định, trạng thái nhà cung cấp và điểm khôi phục. Agent chính đối chiếu báo cáo với tệp, kiểm thử hoặc kết quả quan sát được. |

**Mới trong V3.1:** Module 15 bổ sung *Adaptive Reasoning Effort*, dùng thang 0–100 để đề xuất một trong năm mức từ `minimal` đến `maximum`. Mức đề xuất và mức áp dụng được ghi nhận riêng khi cần. Xem [hướng dẫn chi tiết](adaptive-multi-agent/references/adaptive-reasoning.md) và [lịch sử thay đổi](adaptive-multi-agent/CHANGELOG.md).

## Cài đặt và chạy thử

Nếu đã clone repo và có Python 3.12 trở lên, cài skill bằng một lệnh:

```bash
python scripts/install_skill.py
```

Thêm `--project PATH` để cài riêng dự án. Trình cài đặt giữ nguyên skill nếu thư mục đích đã tồn tại. Chạy `python examples/demo.py` để thử trong một dự án tạm. Xem [`plugin/README.md`](plugin/README.md) để bật công cụ chấm điểm tùy chọn trong OpenCode.

Để cài thủ công:

1. Tải và giải nén [adaptive-multi-agent-v3.1.zip](adaptive-multi-agent-v3.1.zip), hoặc lấy thư mục [`adaptive-multi-agent/`](adaptive-multi-agent/) từ repo.
2. Sao chép **cả thư mục** `adaptive-multi-agent` vào một trong các vị trí:

   | Phạm vi | Đường dẫn sau khi chép |
   | --- | --- |
   | Riêng dự án | `<project>/.opencode/skills/adaptive-multi-agent/SKILL.md` |
   | Toàn cục | `~/.config/opencode/skills/adaptive-multi-agent/SKILL.md` |
   | Toàn cục khi có `XDG_CONFIG_HOME` | `$XDG_CONFIG_HOME/opencode/skills/adaptive-multi-agent/SKILL.md` |

   Trên Windows, `~` là thư mục người dùng (`%USERPROFILE%`). Nếu Desktop hoặc ứng dụng di động kết nối tới máy chủ OpenCode khác, đặt skill trên máy chạy OpenCode.
3. Mở đúng dự án rồi gửi một yêu cầu như:

   > @adaptive-multi-agent Kiểm tra subagent và model hiện có. Hãy dùng STANDARD để khảo sát hai hướng độc lập cho tác vụ này, giữ nguyên model chính và ưu tiên worker miễn phí. Trước khi kết luận, đối chiếu từng phát hiện với mã nguồn hoặc kết quả kiểm thử.

Nếu OpenCode chưa thấy skill, kiểm tra đúng đường dẫn, tránh lồng thêm thư mục cùng tên, và xem quyền nạp skill trong [tài liệu OpenCode](https://opencode.ai/docs/skills).

## GitHub Packages

Workflow phát hành phân phối cùng ZIP dưới dạng hiện vật OCI cho người dùng [ORAS](https://oras.land/). Tải rồi giải nén và cài skill theo các bước trên:

```bash
oras pull ghcr.io/banhmimohanh/adaptive-multi-agent-v3.1:v3.1
```

[GitHub Releases](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/releases) cung cấp tệp ZIP tải trực tiếp qua trình duyệt: bản hiện tại ở [release v3.1](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/releases/tag/v3.1) và gói V3.0 ở [release v3.0](https://github.com/Banhmimohanh/adaptive-multi-agent-v3.1/releases/tag/v3.0).

## Cấu trúc repo

| Thành phần | Nội dung |
| --- | --- |
| [`SKILL.md`](adaptive-multi-agent/SKILL.md) | Điểm nạp chính, gồm 35 module hướng dẫn điều phối. |
| [`policy.json`](adaptive-multi-agent/policy.json) | Mặc định tham khảo cho giới hạn worker, lần thử lại, ngân sách và độ sâu suy luận. |
| [`references/`](adaptive-multi-agent/references/) | [Cách vận hành](adaptive-multi-agent/references/operations.md) và [bảng chọn mức suy luận](adaptive-multi-agent/references/adaptive-reasoning.md). |
| [`templates/`](adaptive-multi-agent/templates/) | Mẫu giao việc, báo cáo và trạng thái theo dự án. |
| [`docs/project-overview.md`](docs/project-overview.md) | Luồng làm việc, ví dụ thực tế, giới hạn và định hướng phát triển. |
| [`adaptive-multi-agent-v3.1.zip`](adaptive-multi-agent-v3.1.zip) | Gói để cài vào OpenCode. |

## Kiểm tra và nâng cấp

Workflow [Validate package](.github/workflows/validate.yml) chạy khi có pull request hoặc cập nhật nhánh `main`. Nó kiểm tra cấu trúc, frontmatter, JSON và sự đồng nhất nội dung giữa nguồn skill và ZIP. Với Python 3.12+, có thể chạy từ gốc repo:

```bash
python scripts/validate_package.py
```

Nếu đang dùng V3.0 đã tùy chỉnh, sao lưu thư mục skill và hợp nhất mục `adaptive_reasoning` từ policy mẫu. Đặt `adaptive_reasoning.enabled` thành `false` để giữ cách chọn mức suy luận trước V3.1. Xem [hướng dẫn đóng góp](CONTRIBUTING.md) để biết cách cập nhật và đóng gói lại.

## Phạm vi hỗ trợ

Gói gồm hướng dẫn, tài liệu và mẫu cấu hình tham khảo. Khả năng chạy agent song song, chuyển tuyến tự động, đo chi phí và điều chỉnh tham số suy luận phụ thuộc vào OpenCode hoặc plugin đang chạy. CI xác minh gói phân phối; việc đánh giá chất lượng model và hạn mức cần thực hiện trên môi trường sử dụng thực tế.
