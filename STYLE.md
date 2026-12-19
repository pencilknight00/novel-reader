# Quy tắc dịch: 恋爱要在模拟后 → "Mô phỏng xong rồi hẵng yêu"

Tác giả: 尺间萤火 (Xích Gian Huỳnh Hỏa). Bối cảnh: Nhật Bản giả tưởng, nhân vật chính xuyên không từ Trung Quốc.

## File đầu ra
`src/chuong-XXX.txt` (XXX = số chương 3 chữ số), UTF-8:
- Dòng 1: `Chương N: <tiêu đề dịch>`
- Dòng 2 để trống, sau đó **mỗi đoạn văn một dòng**, không dòng trống giữa các đoạn.
- Bỏ "(本章完)", bỏ mọi HTML/quảng cáo/script.
- Cuối file (chỉ khi cần): dòng `## Ghi chú` rồi mỗi chú thích một dòng dạng
  `- <cụm từ y hệt trong bản dịch> :: <giải thích ngắn>`.
  build.py gắn tooltip vào **lần xuất hiện đầu tiên** của cụm từ trong chương (không phân biệt hoa thường) và vẫn liệt kê ở cuối chương. Cụm từ phải có trong phần thân (không tính tiêu đề), nếu không build sẽ cảnh báo.

## Khi nào chú thích
- Chỉ chú thích thứ người đọc Việt khó hiểu: điển tích/thành ngữ Hán, văn hoá/phong tục Nhật, tiếng lóng mạng, chơi chữ, chỗ bản dịch phải phóng tác (vd. quy đổi tiền).
- Mỗi khái niệm tối đa 1 lần mỗi chương; giải thích 1–2 câu, có thể kèm chữ gốc trong ngoặc.
- KHÔNG chú thích: tên nhân vật, cách xưng hô, ghi chú quá trình dịch, thứ đã được giải thích ngay trong câu chuyện. Lỗi bản gốc đã sửa thì sửa thầm; chỉ ghi khi việc sửa ảnh hưởng nghĩa.

## Bảng hệ thống
- Giữ ngoặc 【】, mỗi bảng một dòng; nếu bản gốc thiếu 】 thì bổ sung.
- Đánh số lựa chọn thống nhất: `【1. ...; 2. ...; 3. ...; 4. Mô phỏng tự do】`.
- Người kể trong bảng gọi nhân vật chính là "bạn"; hệ thống tự xưng/gọi người dùng là "quý khách".
- Thuật ngữ: 恋爱模拟器 = Trình Mô Phỏng Tình Yêu; 自由模拟 = Mô phỏng tự do; 模拟次数 = lượt mô phỏng; 追求期/热恋期/变故期/温情 = Giai đoạn theo đuổi / yêu say đắm / biến cố / ấm áp; 评分 = Điểm số; 评语/点评 = Lời bình; 结算 = Phần thưởng; 记忆场景 = cảnh tượng ký ức; 属性点 = điểm thuộc tính; 技能点 = điểm kỹ năng; 体质/力量/灵敏/魅力/精神 = Thể chất/Sức mạnh/Nhanh nhẹn/Mị lực/Tinh thần; 前身 = nguyên chủ; 攻略 = công lược; 技能提取 = Trích xuất kỹ năng; 幸福人生 = cuộc đời hạnh phúc; 吹奏部 = câu lạc bộ nhạc kèn; 归家部 = câu lạc bộ về nhà; 私塾 = trường tư thục (lớp học thêm); 宅急便 = Takkyubin.

## Tên riêng (đọc kiểu Nhật)
| Gốc | Dịch |
|---|---|
| 南悠希 | Minami Yuuki |
| 浅野奈绪 | Asano Nao (sau khi cưới trong mô phỏng: Minami Nao) |
| 南心爱 | Minami Kokoa (em gái ruột) |
| 南琉璃 / 南小鸠 | Minami Ruri / Minami Kobato (em họ) |
| 一之濑诗织 | Ichinose Shiori |
| 田中真子 (田中太太) | Tanaka Mako ("bà Tanaka" khi kể, "chị Mako" trong thoại) |
| 南六花 | Minami Rikka |
| 御崎市 / 御崎大学 | thành phố Misaki / Đại học Misaki |
| 井野县 | tỉnh Ino |
| 早稻田大学 | Đại học Waseda |
| 千寿一美 | Senju Kazumi (bạn nữ cùng lớp) |
| 御崎艺术大学 | Đại học Nghệ thuật Misaki |
Tên mới: dùng cách đọc tiếng Nhật thông dụng; ghi vào phần Ghi chú.

## Xưng hô
- Yuuki nghĩ thầm: "mình"; lời kể gọi Yuuki là "cậu".
- Yuuki ↔ Nao ngoài đời / lúc mới quen: Yuuki gọi "chị", xưng "em" (giọng lém lỉnh); Nao gọi "cậu", xưng "tôi" khi sợ hãi/khách sáo; trong đầu Nao gọi "Yuuki-chan".
- Vợ chồng trong mô phỏng: "anh – em".
- Yuuki ↔ Kokoa: "anh – em"; Kokoa gọi "anh hai".
- Lời kể gọi Nao là "cô".
- 姐姐 trêu chọc → "chị"; 家里蹲 → "ru rú trong nhà"; 尼特族 → NEET; 伱 là lỗi gõ của 你.

## Văn phong
- Nhẹ nhàng, hài hước, tự giễu; câu ngắn gọn, tự nhiên kiểu truyện mạng Việt.
- Giữ thành ngữ/điển tích Hán bằng cách nói Việt quen thuộc (vd. "lo bò trắng răng", "cá và tay gấu không thể có cả hai") và chú thích khi cần.
- Đơn vị Nhật giữ nguyên (yên, sake, miso, dogeza); tiền quy đổi sang nhân dân tệ trong bản gốc → đổi sang tiền Việt và chú thích.
- Không thêm, không bớt nội dung; sửa lỗi chính tả rõ ràng của bản gốc và ghi chú lại.

## Mẫu giọng văn (bám theo khi dịch)
- Độc thoại tự giễu của Yuuki: "Mấy người đầu toàn là em gái, nỗi bi ai khó tả này thôi thì bỏ qua đi. Đến cuối cùng mới có một người không phải em gái, thế mà sao mày lại không quen người ta hả!"
- Nội tâm hoảng loạn của Nao: "Toi rồi. Không chỉ bị phát hiện, mà còn bị quay video nữa! Bà ơi, cháu có lỗi với bà, bà phải kiên cường sống tiếp nhé."
- Thoại trêu chọc: "Chị đúng là tự giác tới đáng sợ đấy, không hổ là con biến thái đã nhìn trộm em, chụp lén em, còn nhặt khăn tay của em đưa lên mũi ngửi."
- Bảng hệ thống: "【Bạn quyết định đến trường xem thử. Bây giờ là 8:03, bạn còn 27 phút, dư dả thời gian.】"
- Đoạn trữ tình: "Căn nhà lâu năm không sửa sang ấy, nơi cô không thể bước ra, nơi bạn chọn bước vào, nơi chứa đựng toàn bộ ký ức của bạn và cô, chính là bia mộ của hai người."
