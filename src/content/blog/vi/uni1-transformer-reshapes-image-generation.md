---
title: "Cách gán vai trò khác nhau cho hai ảnh tham chiếu trong Uni-1"
description: "Kết hợp ảnh một chiếc ghế với mẫu vải và viết chỉ dẫn tách biệt hình dạng khỏi chất liệu. Chẩn đoán các thay đổi về đường nét và tỷ lệ hoa văn."
tags: ["Ảnh tham chiếu", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-6.png"
lang: "vi"
updatedDate: "2026-12-27"
---

Dùng một chiếc ghế gỗ trơn làm ảnh tham chiếu A và ảnh cận cảnh vải dệt làm ảnh tham chiếu B. Mục tiêu là bọc lại phần đệm ngồi mà vẫn giữ chiếc ghế nhận ra được.

[Bài tổng quan kỹ thuật của Luma](https://lumalabs.ai/uni-1/tech-specs) mô tả một mô hình transformer xử lý thông tin hình ảnh và văn bản cùng lúc. Với một bản tóm tắt ngắn gọn, hãy nêu rõ mục đích của từng ảnh đầu vào. Kiểm tra xem giao diện bạn chọn có chấp nhận nhiều ảnh tham chiếu hay không trước khi bắt đầu.

## Nói với công cụ chỉnh sửa biết mỗi ảnh tham chiếu kiểm soát điều gì

> Ảnh A kiểm soát hình dạng chiếc ghế, góc máy, chân ghế và lớp hoàn thiện gỗ. Ảnh B cung cấp hoa văn dệt và màu sắc chỉ cho phần đệm ngồi. Giữ phần tựa lưng nguyên gỗ. Cho khoảng sáu lần lặp hoa văn vải phủ ngang phần đệm.

## Chẩn đoán kết quả

- **Vải lan sang cả chân ghế.** Cắt ảnh B thành một mẫu vải phẳng không có cạnh đồ nội thất và nhắc lại ràng buộc chỉ áp dụng cho phần đệm.
- **Phần tựa lưng đổi hình dạng.** Chạy ảnh A một mình với một chiếc đệm trơn trước. Nếu hình dạng đã bị lệch, hãy sửa cách cắt khung ảnh nguồn trước khi thêm ảnh B.
- **Hoa văn trông quá lớn.** Dùng mẫu vải hiển thị nhiều lần lặp và nêu rõ số lần lặp mong muốn trên phần đệm.

Lưu thứ tự ảnh tham chiếu cùng với bản tóm tắt chỉ dẫn. Đổi tệp mà không đổi nhãn của chúng sẽ khiến lần chạy tiếp theo rất khó lý giải. Nếu muốn một điểm khởi đầu đơn giản hơn, hãy thử [một ảnh tham chiếu và một thay đổi về bề mặt](/vi/luma-uni1-paradigm-revolution/).
