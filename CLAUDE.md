# NovelTranslator

Dịch truyện mạng Trung → Việt cho người dùng đọc, rồi đăng lên trang đọc riêng.
Truyện hiện tại: 恋爱要在模拟后 (尺间萤火) → "Mô phỏng xong rồi hẵng yêu".

## Khi người dùng dán một chương (HTML thô từ web truyện)
1. Đọc `STYLE.md` (bảng tên, thuật ngữ, xưng hô, văn phong, quy tắc chú thích). **Bắt buộc mỗi session.**
2. Đọc chương đã dịch gần nhất trong `src/` (ít nhất phần cuối) để nối mạch, giữ giọng văn và xưng hô.
3. Lấy phần truyện trong HTML (bỏ quảng cáo, script, "(本章完)"), dịch trọn vẹn, không tóm tắt.
4. Ghi `src/chuong-XXX.txt` đúng định dạng trong STYLE.md.
5. Có tên riêng / thuật ngữ mới → bổ sung vào bảng trong `STYLE.md`.
6. Chạy `python3 build.py`, sửa mọi cảnh báo "note term not found".
7. Tự `git add -A && git commit -m "Add chapter N" && git push` (không cần hỏi), chờ GitHub Pages build xong rồi báo link.

Dán nhiều chương một lúc: dịch **tuần tự** từng chương, không chia cho subagent (ưu tiên văn phong nhất quán), build + push một lần ở cuối.

## Cấu trúc
- `src/chuong-XXX.txt`: bản dịch (nguồn sự thật). Sửa câu chữ ở đây rồi build lại.
- `template.html`: giao diện trang đọc (cài đặt nền/phông/cỡ chữ, thanh tiến độ, tooltip chú thích, phím ←/→).
- `build.py`: sinh `chuong-XXX.html` + `index.html` (mục lục). Không sửa tay các file HTML sinh ra.
- `STYLE.md`: quy tắc dịch.

## Xuất bản
- Repo: github.com/pencilknight00/novel-reader (tài khoản GitHub **cá nhân**; git identity riêng của repo dùng email noreply, không dùng email công ty).
- Trang: https://pencilknight00.github.io/novel-reader/
- Kiểm tra build: `gh api repos/pencilknight00/novel-reader/pages/builds/latest --jq .status`.
- Pages từng bị tắt không rõ lý do (404). Nếu `gh api repos/pencilknight00/novel-reader/pages` trả 404: bật lại bằng
  `gh api -X POST repos/pencilknight00/novel-reader/pages -f "source[branch]=main" -f "source[path]=/"` và báo người dùng kiểm tra email GitHub.
- Không đăng lên claude.ai artifact.
