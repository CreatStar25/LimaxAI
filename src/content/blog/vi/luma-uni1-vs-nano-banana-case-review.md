---
title: "Uni-1 so với Nano Banana cho ảnh sản phẩm: kế hoạch kiểm thử đặt cạnh nhau"
description: "So sánh hai trình chỉnh sửa ảnh bằng một bức ảnh chai duy nhất. Kiểm tra độ trung thực của nhãn, đường viền chai và bóng tiếp xúc trước khi chọn ảnh cho thương mại điện tử."
tags: ["Ảnh sản phẩm", "Uni-1", "Luma AI", "Nano Banana"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-2.png"
lang: "vi"
updatedDate: "2026-12-27"
---

Một ảnh sản phẩm có hai nhiệm vụ. Nó phải trông hấp dẫn ở kích thước ảnh thu nhỏ và hiển thị đúng sản phẩm khi người mua phóng to. Dùng bảng kiểm thử này để so sánh Uni-1 và Nano Banana trên cùng một tác vụ. Bảng này không chứa kết quả thắng/thua đã được đo lường.

## Thiết lập phép so sánh

Chụp ảnh một chiếc chai có đường nối nắp nhìn thấy được và nhãn ngắn, chữ rõ. Dùng cùng một tệp nguồn, tỷ lệ khung hình và câu lệnh cho cả hai trình chỉnh sửa. Ghi lại chính xác các biến thể mô hình, ngày và kích thước xuất ảnh. Tắt tính năng tự động nâng cấp câu lệnh nếu có thể, và ghi lại nếu bạn không làm được.

> Đặt chiếc chai này trên đá vôi màu nhạt dưới ánh sáng cửa sổ dịu từ bên trái. Giữ nguyên nắp, hình dáng chai, nhãn và toàn bộ chữ. Cho thấy toàn bộ đáy chai và một bóng ngắn đổ về bên phải.

## Chấm điểm từng ảnh xuất

| Hạng mục | Điều kiện đạt |
|---|---|
| Nhãn | Mọi ký tự và ngắt dòng khớp với bản gốc ở kích thước đầy đủ |
| Đường viền | Độ rộng nắp và đường cong vai chai khớp khi chồng lên ảnh nguồn |
| Độ bám nền | Bóng chạm đáy chai và lan xa về phía cửa sổ |
| Ảnh thu nhỏ | Các cạnh chai vẫn rõ nét ở kích thước dùng trong cửa hàng |

Loại bỏ bất kỳ ảnh nào có nhãn sai, dù các hạng mục khác đạt. Nếu không trình chỉnh sửa nào giữ được phần chữ, hãy giữ ảnh cắt gốc và dùng cảnh do AI tạo ra làm nền. Đưa thời gian che mask và chỉnh sửa bóng đổ vào cân nhắc trong quyết định cuối cùng của bạn.

Ở nửa sau của bài kiểm thử, hãy mở [hướng dẫn Nano Banana 2](/vi/nanobanana2-ecommerce-viral-selling-points/).
