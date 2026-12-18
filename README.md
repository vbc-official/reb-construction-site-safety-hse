# Thiết lập quy trình An toàn lao động công trường xây dựng (HSE)

> **Nhóm chuyên môn:** Bất động sản, Xây dựng & Đấu thầu | **Kho độc lập:** `vbc-official/reb-construction-site-safety-hse` | **Giấy phép:** MIT

Xây dựng kế hoạch và quy trình quản lý An toàn - Sức khỏe - Môi trường (HSE) trên công trường xây dựng: đánh giá rủi ro (JSA/HIRADC), cấp phép làm việc nguy hiểm (PTW), đào tạo an toàn và ứng phó sự cố.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Thiết lập quy trình An toàn lao động công trường xây dựng (HSE)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Trước khi khởi công xây dựng công trình dân dụng, nhà xưởng hoặc cải tạo sửa chữa quy mô lớn.
- Khi chuẩn bị triển khai các công việc có rủi ro cao: làm việc trên cao, không gian hạn chế, đào sâu, cẩu lắp nặng, hàn cắt sinh nhiệt.
- Khi chủ đầu tư hoặc tổng thầu cần thiết lập bộ quy chuẩn HSE để kiểm soát nhà thầu phụ và vượt qua các đợt thanh tra an toàn.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `reb-construction-site-safety-hse` để thực hiện: Thiết lập quy trình An toàn lao động công trường xây dựng (HSE)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Thiết lập quy trình An toàn lao động công trường xây dựng (HSE)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Thiết lập quy trình An toàn lao động công trường xây dựng (HSE)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật An toàn, vệ sinh lao động số 84/2015/QH13 và Nghị định 44/2016/NĐ-CP về huấn luyện, kiểm định kỹ thuật an toàn lao động.
- QCVN 18:2021/BXD - Quy chuẩn kỹ thuật quốc gia về An toàn trong thi công xây dựng.
- Tiêu chuẩn ISO 45001:2018 (Hệ thống quản lý an toàn và sức khỏe nghề nghiệp) và các quy định về PCCC công trường.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Đặc điểm công trường và hạng mục thi công** | Quy mô công trình, số tầng, biện pháp thi công chính (hầm sâu, cẩu tháp, giàn giáo), số lượng công nhân cao điểm. |
| **Danh mục thiết bị và hóa chất sử dụng** | Cần trục tháp, vận thăng lồng, xe nâng, máy hàn, bình khí nén, hóa chất chống thấm/sơn. |
| **Nhân sự phụ trách an toàn (HSE Officer)** | Số lượng cán bộ an toàn chuyên trách, chứng chỉ huấn luyện an toàn nhóm 1-6 của công nhân và chỉ huy trưởng. |
| **Yêu cầu đặc thù của Chủ đầu tư** | Nội quy an toàn riêng của khu công nghiệp, nhà máy đang vận hành hoặc tòa nhà đang hoạt động. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Đặc điểm công trường và hạng mục thi công": "<Quy mô công trình, số tầng, biện pháp thi công c>",
  "Danh mục thiết bị và hóa chất sử dụng": "<Cần trục tháp, vận thăng lồng, xe nâng, máy hàn,>",
  "Nhân sự phụ trách an toàn (HSE Officer)": "<Số lượng cán bộ an toàn chuyên trách, chứng chỉ >",
  "Yêu cầu đặc thù của Chủ đầu tư": "<Nội quy an toàn riêng của khu công nghiệp, nhà m>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Nhận diện mối nguy và đánh giá rủi ro (HIRADC / JSA)
  - Lập bảng nhận diện mối nguy cho từng giai đoạn thi công (ép cọc, đào đất, kết cấu, MEP, hoàn thiện) và xếp hạng rủi ro theo Ma trận Xác suất x Mức độ nghiêm trọng.
  - Lập Phân tích an toàn công việc (JSA) cho các hạng mục đặc thù trước khi cho công nhân tiếp cận vị trí làm việc.

### Bước 2: Kiểm tra điều kiện đầu vào: Huấn luyện, Bảo hiểm và Kiểm định thiết bị
  - Kiểm tra hồ sơ công nhân trước khi vào cổng: CCCD, thẻ an toàn lao động (nhóm 3 đối với công việc có yêu cầu nghiêm ngặt), bảo hiểm tai nạn.
  - Kiểm tra tem kiểm định an toàn còn hạn của cẩu tháp, vận thăng, giàn giáo treo, tời nâng và chứng chỉ vận hành của thợ lái.

### Bước 3: Áp dụng hệ thống Giấy phép làm việc (Permit to Work - PTW)
  - Bắt buộc cấp PTW hàng ngày cho 5 nhóm công việc nguy hiểm: Làm việc trên cao (>= 2m), Sinh nhiệt (hàn cắt), Không gian hạn chế (hố sâu, bể ngầm), Đào đất sâu và Nâng hạ nặng.
  - Tổ chức họp an toàn đầu giờ (Toolbox Talk 10-15 phút) mỗi sáng để phổ biến mối nguy trong ngày.

### Bước 4: Kiểm tra hiện trường, trang bị PPE và vệ sinh môi trường
  - Bắt buộc 100% nhân sự trong công trường mang đủ PPE cơ bản (mũ, giày mũi thép, áo phản quang) và PPE chuyên dụng (dây đai an toàn 2 móc, mặt nạ hàn).
  - Kiểm tra che chắn hố mở, lan can an toàn, lưới chống rơi, tủ điện thi công có ELCB/RCCB chống giật và hệ thống rửa xe ra vào công trường.

### Bước 5: Thiết lập phương án ứng phó khẩn cấp và điều tra sự cố
  - Bố trí tủ thuốc sơ cứu, băng ca, bình chữa cháy, điểm tập kết khẩn cấp và danh sách số điện thoại cấp cứu gần nhất.
  - Ghi nhận, điều tra mọi sự cố/suýt tai nạn (Near-miss) để tìm nguyên nhân gốc rễ và ban hành biện pháp khắc phục phòng ngừa.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Quy tắc độ cao >= 2m (QCVN 18:2021/BXD): Mọi công việc ở độ cao từ 2m trở lên bắt buộc phải có sàn thao tác an toàn có lan can hoặc phải đeo dây đai an toàn toàn thân móc vào điểm neo chắc chắn.
- Tỷ lệ cán bộ an toàn: Công trường có quy mô lớn cần bố trí cán bộ chuyên trách an toàn theo tỷ lệ phù hợp (thông thường 1 HSE/50-100 công nhân tùy mức độ rủi ro).
- Mọi tủ điện tạm tại công trường bắt buộc phải có aptomat chống dòng rò (ELCB/RCCB <= 30mA) và dây tiếp địa an toàn.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Công nhân thời vụ vào công trường làm việc ngay mà chưa qua huấn luyện an toàn đầu vào (Safety Induction) và chưa có bảo hiểm tai nạn.
- [!] Giàn giáo lắp dựng thiếu giằng chéo, thiếu mâm thao tác hoặc không có thẻ kiểm tra an toàn giàn giáo (Scaffolding Tag).
- [!] Đấu nối điện thi công trực tiếp không qua phích cắm công nghiệp và không có thiết bị chống giật, gây nguy cơ điện giật cao trong mùa mưa.

### Checklist đầu ra bắt buộc
- [ ] Kế hoạch tổng hợp về An toàn lao động công trường (HSE Plan).
- [ ] Bảng đánh giá rủi ro HIRADC và mẫu Phân tích an toàn công việc (JSA).
- [ ] Bộ mẫu Giấy phép làm việc (PTW) cho công việc trên cao, sinh nhiệt, không gian hạn chế, nâng hạ.
- [ ] Checklist kiểm tra an toàn công trường hàng ngày/hàng tuần và quy trình ứng phó khẩn cấp.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/reb-construction-site-safety-hse.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\reb-construction-site-safety-hse` (Windows) hoặc `~/.gemini/config/plugins/reb-construction-site-safety-hse` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/reb-construction-site-safety-hse/` vào `.agents/skills/reb-construction-site-safety-hse` hoặc `.claude/skills/reb-construction-site-safety-hse`.

### Cấu trúc tệp trong Repository
```text
reb-construction-site-safety-hse/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/reb-construction-site-safety-hse/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
