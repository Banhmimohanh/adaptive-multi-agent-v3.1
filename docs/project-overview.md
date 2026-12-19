# Thiết kế và định hướng

## Bài toán dự án giải quyết

Dự án cung cấp một cách làm việc nhất quán cho agent chính trong OpenCode: giao đúng việc cho đúng agent, điều phối phần việc phụ thuộc, phục hồi từ điểm đã xác minh và giữ người dùng biết việc gì thật sự hoàn tất. Có thể bắt đầu bằng một vai trò và thêm agent khi nhiệm vụ có phần độc lập hoặc cần kiểm chứng riêng.

Ba tiêu chí định hướng:

1. **Có thể kiểm chứng:** báo cáo hoàn thành đi kèm lệnh kiểm thử, tệp, kết quả đọc hoặc giới hạn quan sát.
2. **Chi phí tương xứng:** dùng model có khả năng phù hợp và được người dùng cho phép, đặt giới hạn lần thử lại và giữ lựa chọn model chính khi đã khóa.
3. **Có thể tiếp tục:** lưu quyết định và trạng thái quan trọng theo dự án để tiếp tục phần còn lại khi phiên làm việc hoặc nhà cung cấp gặp sự cố.

## Luồng làm việc

```mermaid
flowchart LR
    Goal["Yêu cầu và tiêu chí nghiệm thu"] --> Discover["Kiểm tra quyền, agent và model"]
    Discover --> Plan["Chia việc và xác định phụ thuộc"]
    Plan --> Work["Giao việc với phạm vi rõ ràng"]
    Work --> Verify["Đối chiếu bằng chứng và kiểm thử"]
    Verify --> Report["Bàn giao và ghi tiến độ"]
    Work -->|Lỗi có thể phục hồi| Recover["Lưu mốc và chọn phương án phù hợp"]
    Recover --> Work
```

Agent chính chịu trách nhiệm tích hợp. Hai agent có thể khảo sát song song, nhưng khi chỉnh sửa họ cần quyền sở hữu tệp riêng hoặc phải làm theo thứ tự. Kết quả chưa được đối chiếu được ghi là chưa xác minh. Tác vụ quan trọng có thể cần kiểm tra độc lập trước khi báo xong.

| Chế độ | Trường hợp dùng |
| --- | --- |
| `QUICK` | Một việc nhỏ, rõ ràng, agent chính xử lý trực tiếp. |
| `STANDARD` | Một nhóm nhỏ với phần việc và tiêu chí nghiệm thu rõ ràng. |
| `DEEP` | Điều tra khó, độ rủi ro cao hoặc cần phản biện độc lập. |
| `SWARM` | Nhiều việc độc lập và OpenCode có thể chạy worker đồng thời. |
| `RECOVERY` | Tiếp tục từ mốc đã xác minh sau lỗi hoặc gián đoạn. |

## Chọn mức suy luận trong V3.1

Mỗi yếu tố được chấm từ 0 đến 4. Skill tính điểm trên 100 theo công thức `tổng(trọng số × mức / 4)` và làm tròn.

| Yếu tố | Trọng số |
| --- | ---: |
| Độ phức tạp | 30 |
| Độ bất định | 25 |
| Mức phụ thuộc | 15 |
| Hậu quả nếu sai | 20 |
| Độ khó kiểm chứng | 10 |

Ví dụ, mức `3/2/1/2/2` cho năm yếu tố tương ứng cho khoảng **54 điểm**, đề xuất `medium`. Với việc trọng yếu, policy mặc định đặt ngưỡng tối thiểu logic là `high`. Mức đề xuất chỉ được áp dụng nếu host và model có tham số tương ứng và việc áp dụng được cho phép; nếu thiếu hỗ trợ, giữ mức đang có. Xem [bảng điểm và ví dụ đầy đủ](../adaptive-multi-agent/references/adaptive-reasoning.md).

## Ví dụ: thêm nhập dữ liệu CSV

Agent chính có thể giao một agent khảo sát định dạng hiện tại và một agent khảo sát bộ kiểm thử. Khi hai kết quả đã được đối chiếu, một agent phụ trách phần đọc dữ liệu và một agent khác kiểm thử theo hợp đồng đã thống nhất. Chỉ bàn giao khi các trường hợp tệp hợp lệ, thiếu cột và sai định dạng có kết quả cụ thể. Nếu một model hết hạn mức, giữ phần đã làm và chuyển phần còn lại sang tuyến đã được cho phép, hoặc báo rõ phần đang bị chặn.

## Trạng thái và hướng phát triển

**Đã có trong V3.1:** 35 module hướng dẫn, policy tham khảo, quy tắc chọn mức suy luận, mẫu giao việc và trạng thái, cùng quy trình kiểm tra gói phát hành.

**Mới trong V3.2:** [Hướng dẫn tích hợp OMO tùy chọn](../adaptive-multi-agent/references/omo-integration.md) để xác minh khả năng của runtime, phân định ai điều phối tác vụ và tránh thử lại trùng. Gói v3.2 không cài hoặc chạy OMO.

**Hướng phát triển đề xuất:** thêm các kịch bản mẫu theo loại nhiệm vụ, duy trì bảng tính năng đã kiểm chứng theo phiên bản OpenCode và mở rộng kiểm thử việc nạp skill. Những tích hợp tự động sâu hơn, như khôi phục phiên hoặc đo chi phí theo model, cần được đánh giá với runtime và dữ liệu thực tế trước khi công bố hỗ trợ.

Đọc thêm [tài liệu vận hành](../adaptive-multi-agent/references/operations.md), [policy mẫu](../adaptive-multi-agent/policy.json) và [lịch sử thay đổi](../adaptive-multi-agent/CHANGELOG.md).
