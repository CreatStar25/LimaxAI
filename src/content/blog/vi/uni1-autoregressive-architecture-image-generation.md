---
title: "Autoregressive generation nghĩa là gì trong Luma Uni-1"
description: "Hướng dẫn giải thích đơn giản về chuỗi, ngữ cảnh và chỉnh sửa ảnh trong Uni-1, kèm ví dụ thực tế giúp phân biệt thiết kế mô hình với kết quả nhìn thấy được."
tags: ["Mô hình tự hồi quy", "Uni-1", "Luma AI"]
pubDate: "2026-03-24"
heroImage: "https://img.limaxai.com/aiweb/limaxai-blog-Uni1-9.png"
lang: "vi"
updatedDate: "2026-12-27"
---

Khi bạn yêu cầu một cuốn sách đỏ nằm bên dưới chiếc cốc xanh, từ "bên dưới" cũng quan trọng ngang các tên màu sắc. Nó chỉ định một mối quan hệ mà kết quả đầu ra phải thể hiện được.

## Thuật ngữ kỹ thuật nghĩa là gì

[Mô tả kỹ thuật của Luma](https://lumalabs.ai/uni-1/tech-specs) xác định đây là một thiết kế autoregressive. Nói một cách đơn giản, mỗi phần tử tiếp theo được dự đoán dựa trên ngữ cảnh có sẵn ở các bước trước trong chuỗi. Ngữ cảnh đó có thể bao gồm biểu diễn của cả ngôn ngữ lẫn hình ảnh.

Một ví dụ tương tự bằng văn bản sẽ giúp hình dung. Sau cụm "chiếc cốc đặt trên", vẫn còn nhiều cách kết thúc có thể xảy ra. Việc cung cấp cho hệ thống một bức ảnh chụp một cuốn sách đỏ cụ thể sẽ bổ sung thông tin về vật thể mà bạn đang nói đến. Ví dụ tương tự này không xác định thứ tự mà các điểm ảnh riêng lẻ xuất hiện.

## Thử kiểm tra một mối quan hệ

> Đặt một chiếc cốc gốm màu xanh lên một cuốn sách đỏ đang đóng. mép trước của cuốn sách nên che một phần nhỏ cây bút chì màu vàng nằm phía sau nó.

Hãy vẽ hình chiếu bên cạnh ra giấy trước. Vật nào đỡ chiếc cốc? mép nào nên bị che đi? Bây giờ chỉ đổi "phía sau" thành "phía trước" rồi xem xét lại cây bút chì.

Nếu cây bút chì không bao giờ di chuyển, bạn đã tìm ra điều gì đó về yêu cầu đó. Chỉ riêng một cặp hình ảnh không thể bộc lộ biểu diễn nội bộ hay chứng minh nguyên nhân thất bại. Muốn thử một kiểm tra khác, [gán vai trò cho hai ảnh tham chiếu](/vi/uni1-transformer-reshapes-image-generation/).
