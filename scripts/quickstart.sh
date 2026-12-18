#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="337"
SKILL_SLUG="reb-construction-site-safety-hse"
REPO_URL="https://github.com/vbc-official/reb-construction-site-safety-hse.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Đặc điểm công trường và hạng mục thi công" "Quy mô công trình, số tầng, biện pháp thi công chính (hầm sâu, cẩu tháp, giàn giáo), số lượng công nhân cao điểm."
  printf '  - %s: %s\n' "Danh mục thiết bị và hóa chất sử dụng" "Cần trục tháp, vận thăng lồng, xe nâng, máy hàn, bình khí nén, hóa chất chống thấm/sơn."
  printf '  - %s: %s\n' "Nhân sự phụ trách an toàn (HSE Officer)" "Số lượng cán bộ an toàn chuyên trách, chứng chỉ huấn luyện an toàn nhóm 1-6 của công nhân và chỉ huy trưởng."
  printf '  - %s: %s\n' "Yêu cầu đặc thù của Chủ đầu tư" "Nội quy an toàn riêng của khu công nghiệp, nhà máy đang vận hành hoặc tòa nhà đang hoạt động."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Kế hoạch tổng hợp về An toàn lao động công trường (HSE Plan)."
  printf '%s\n' "2. [ ] Bảng đánh giá rủi ro HIRADC và mẫu Phân tích an toàn công việc (JSA)."
  printf '%s\n' "3. [ ] Bộ mẫu Giấy phép làm việc (PTW) cho công việc trên cao, sinh nhiệt, không gian hạn chế, nâng hạ."
  printf '%s\n' "4. [ ] Checklist kiểm tra an toàn công trường hàng ngày/hàng tuần và quy trình ứng phó khẩn cấp."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
