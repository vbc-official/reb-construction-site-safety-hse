#!/usr/bin/env python3
"""Python runner and input validator for reb-construction-site-safety-hse."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "337",
  "slug": "reb-construction-site-safety-hse",
  "title": "Thiết lập quy trình An toàn lao động công trường xây dựng (HSE)",
  "description": "Xây dựng kế hoạch và quy trình quản lý An toàn - Sức khỏe - Môi trường (HSE) trên công trường xây dựng: đánh giá rủi ro (JSA/HIRADC), cấp phép làm việc nguy hiểm (PTW), đào tạo an toàn và ứng phó sự cố.",
  "category": "Bất động sản, Xây dựng & Đấu thầu",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Đặc điểm công trường và hạng mục thi công",
      "detail": "Quy mô công trình, số tầng, biện pháp thi công chính (hầm sâu, cẩu tháp, giàn giáo), số lượng công nhân cao điểm."
    },
    {
      "field": "Danh mục thiết bị và hóa chất sử dụng",
      "detail": "Cần trục tháp, vận thăng lồng, xe nâng, máy hàn, bình khí nén, hóa chất chống thấm/sơn."
    },
    {
      "field": "Nhân sự phụ trách an toàn (HSE Officer)",
      "detail": "Số lượng cán bộ an toàn chuyên trách, chứng chỉ huấn luyện an toàn nhóm 1-6 của công nhân và chỉ huy trưởng."
    },
    {
      "field": "Yêu cầu đặc thù của Chủ đầu tư",
      "detail": "Nội quy an toàn riêng của khu công nghiệp, nhà máy đang vận hành hoặc tòa nhà đang hoạt động."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Nhận diện mối nguy và đánh giá rủi ro (HIRADC / JSA)",
      "actions": [
        "Lập bảng nhận diện mối nguy cho từng giai đoạn thi công (ép cọc, đào đất, kết cấu, MEP, hoàn thiện) và xếp hạng rủi ro theo Ma trận Xác suất x Mức độ nghiêm trọng.",
        "Lập Phân tích an toàn công việc (JSA) cho các hạng mục đặc thù trước khi cho công nhân tiếp cận vị trí làm việc."
      ]
    },
    {
      "stepTitle": "Kiểm tra điều kiện đầu vào: Huấn luyện, Bảo hiểm và Kiểm định thiết bị",
      "actions": [
        "Kiểm tra hồ sơ công nhân trước khi vào cổng: CCCD, thẻ an toàn lao động (nhóm 3 đối với công việc có yêu cầu nghiêm ngặt), bảo hiểm tai nạn.",
        "Kiểm tra tem kiểm định an toàn còn hạn của cẩu tháp, vận thăng, giàn giáo treo, tời nâng và chứng chỉ vận hành của thợ lái."
      ]
    },
    {
      "stepTitle": "Áp dụng hệ thống Giấy phép làm việc (Permit to Work - PTW)",
      "actions": [
        "Bắt buộc cấp PTW hàng ngày cho 5 nhóm công việc nguy hiểm: Làm việc trên cao (>= 2m), Sinh nhiệt (hàn cắt), Không gian hạn chế (hố sâu, bể ngầm), Đào đất sâu và Nâng hạ nặng.",
        "Tổ chức họp an toàn đầu giờ (Toolbox Talk 10-15 phút) mỗi sáng để phổ biến mối nguy trong ngày."
      ]
    },
    {
      "stepTitle": "Kiểm tra hiện trường, trang bị PPE và vệ sinh môi trường",
      "actions": [
        "Bắt buộc 100% nhân sự trong công trường mang đủ PPE cơ bản (mũ, giày mũi thép, áo phản quang) và PPE chuyên dụng (dây đai an toàn 2 móc, mặt nạ hàn).",
        "Kiểm tra che chắn hố mở, lan can an toàn, lưới chống rơi, tủ điện thi công có ELCB/RCCB chống giật và hệ thống rửa xe ra vào công trường."
      ]
    },
    {
      "stepTitle": "Thiết lập phương án ứng phó khẩn cấp và điều tra sự cố",
      "actions": [
        "Bố trí tủ thuốc sơ cứu, băng ca, bình chữa cháy, điểm tập kết khẩn cấp và danh sách số điện thoại cấp cứu gần nhất.",
        "Ghi nhận, điều tra mọi sự cố/suýt tai nạn (Near-miss) để tìm nguyên nhân gốc rễ và ban hành biện pháp khắc phục phòng ngừa."
      ]
    }
  ],
  "rules": [
    "Quy tắc độ cao >= 2m (QCVN 18:2021/BXD): Mọi công việc ở độ cao từ 2m trở lên bắt buộc phải có sàn thao tác an toàn có lan can hoặc phải đeo dây đai an toàn toàn thân móc vào điểm neo chắc chắn.",
    "Tỷ lệ cán bộ an toàn: Công trường có quy mô lớn cần bố trí cán bộ chuyên trách an toàn theo tỷ lệ phù hợp (thông thường 1 HSE/50-100 công nhân tùy mức độ rủi ro).",
    "Mọi tủ điện tạm tại công trường bắt buộc phải có aptomat chống dòng rò (ELCB/RCCB <= 30mA) và dây tiếp địa an toàn."
  ],
  "pitfalls": [
    "Công nhân thời vụ vào công trường làm việc ngay mà chưa qua huấn luyện an toàn đầu vào (Safety Induction) và chưa có bảo hiểm tai nạn.",
    "Giàn giáo lắp dựng thiếu giằng chéo, thiếu mâm thao tác hoặc không có thẻ kiểm tra an toàn giàn giáo (Scaffolding Tag).",
    "Đấu nối điện thi công trực tiếp không qua phích cắm công nghiệp và không có thiết bị chống giật, gây nguy cơ điện giật cao trong mùa mưa."
  ],
  "checklist": [
    "Kế hoạch tổng hợp về An toàn lao động công trường (HSE Plan).",
    "Bảng đánh giá rủi ro HIRADC và mẫu Phân tích an toàn công việc (JSA).",
    "Bộ mẫu Giấy phép làm việc (PTW) cho công việc trên cao, sinh nhiệt, không gian hạn chế, nâng hạ.",
    "Checklist kiểm tra an toàn công trường hàng ngày/hàng tuần và quy trình ứng phó khẩn cấp."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
