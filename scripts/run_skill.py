#!/usr/bin/env python3
"""Python runner and input validator for tax-inspection-defense-playbook."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "050",
  "slug": "tax-inspection-defense-playbook",
  "title": "Chuẩn bị hồ sơ giải trình và bảo vệ số liệu khi thanh tra kiểm tra thuế",
  "description": "Xây dựng bộ hồ sơ giải trình chuẩn chỉnh, tổ chức rà soát rủi ro trước khi đoàn thanh tra/kiểm tra thuế làm việc tại trụ sở, ứng phó các chuyên đề trọng điểm (hóa đơn rủi ro, chi phí B4, chuyển giá, doanh thu) và xử lý biên bản thanh tra.",
  "category": "Thuế & Kế toán Doanh nghiệp 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Quyết định thanh tra/kiểm tra",
      "detail": "Phạm vi niên độ (ví dụ 2022 - 2025), sắc thuế kiểm tra, thời hạn làm việc và thành phần đoàn."
    },
    {
      "field": "Bộ hồ sơ thuế & BCTC các năm",
      "detail": "Toàn bộ tờ khai thuế, BCTC, sổ cái, sổ chi tiết (file mềm Excel và bản cứng đã ký đóng dấu)."
    },
    {
      "field": "Hợp đồng & chứng từ gốc",
      "detail": "Hợp đồng kinh tế, biên bản nghiệm thu, hóa đơn đầu ra/vào, chứng từ thanh toán ngân hàng, hồ sơ lương thưởng."
    },
    {
      "field": "Báo cáo rà soát rủi ro nội bộ",
      "detail": "Danh sách các điểm yếu tiềm ẩn (hóa đơn nhà cung cấp bỏ trốn, chi phí tiền mặt >= 5tr/20tr, chênh lệch doanh thu)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Rà soát rủi ro và tự khai bổ sung trước ngày công bố Quyết định",
      "actions": [
        "Nếu chưa có Quyết định thanh tra/kiểm tra: rà soát toàn bộ hóa đơn rủi ro, chi phí thiếu chứng từ để lập 01/KHBS tự nguyện (được miễn phạt 20% khai sai).",
        "Nếu đã nhận Quyết định: chuẩn bị phòng làm việc riêng, cử đầu mối phát ngôn duy nhất (Kế toán trưởng/Giám đốc tài chính) làm việc với đoàn."
      ]
    },
    {
      "stepTitle": "Đóng gói dữ liệu sổ sách và chứng từ theo yêu cầu đoàn",
      "actions": [
        "Chuẩn bị dữ liệu file mềm (Sổ nhật ký chung, Sổ chi tiết các TK, Bảng tổng hợp công nợ, Bảng khấu hao, Bảng lương) sạch sẽ, nhất quán.",
        "Sắp xếp chứng từ giấy theo tháng/quý khớp với số thứ tự bút toán; chỉ cung cấp đúng tài liệu thuộc phạm vi niên độ trong Quyết định."
      ]
    },
    {
      "stepTitle": "Chuẩn bị hồ sơ bảo vệ cho 5 chuyên đề thường bị xuất toán nhất",
      "actions": [
        "Chuyên đề 1 (Hóa đơn đầu vào của DN bỏ địa chỉ KD): chuẩn bị bộ chứng minh giao dịch thực tế (hợp đồng, phiếu nhập kho, vận chuyển, ủy nhiệm chi, hàng hóa đã bán ra/sử dụng).",
        "Chuyên đề 2 (Doanh thu & Thời điểm xuất HĐ): đối chiếu 3 chiều, giải trình các khoản đặt cọc, hàng khuyến mãi hoặc nghiệm thu theo giai đoạn.",
        "Chuyên đề 3 (Chi phí nhân công & B4): cung cấp đầy đủ HĐLĐ, quy chế lương thưởng, bảng chấm công, chứng từ chi trả và bảng kê B4."
      ]
    },
    {
      "stepTitle": "Đối thoại kỹ thuật và xử lý Dự thảo Biên bản kiểm tra",
      "actions": [
        "Ghi chép đầy đủ biên bản làm việc hàng ngày; yêu cầu đoàn trích dẫn rõ căn cứ pháp lý (Điều, Khoản, Nghị định/Thông tư) cho từng khoản dự kiến truy thu.",
        "Nếu không đồng ý với một số nội dung trong Dự thảo Biên bản, chuẩn bị văn bản giải trình kèm bằng chứng thực tế để bảo lưu ý kiến hoặc đề nghị xem xét lại trước khi ký."
      ]
    },
    {
      "stepTitle": "Thực hiện Quyết định xử lý sau thanh tra và điều chỉnh sổ sách",
      "actions": [
        "Nộp đầy đủ tiền thuế truy thu, tiền phạt (20%) và tiền chậm nộp (0,03%/ngày) theo Quyết định xử lý vi phạm hành chính đúng hạn (hoặc làm thủ tục khiếu nại nếu có căn cứ pháp lý vững chắc).",
        "Cập nhật ngay số lỗ giảm trừ (nếu có) và số thuế GTGT được khấu trừ điều chỉnh trên sổ sách và tờ khai kỳ hiện tại."
      ]
    }
  ],
  "rules": [
    "Mức phạt hành vi khai sai dẫn đến thiếu số thuế phải nộp: 20% trên số thuế truy thu + Tiền chậm nộp 0,03%/ngày.",
    "Nguyên tắc bảo vệ hóa đơn rủi ro: Phải chứng minh giao dịch là có thật (Hợp đồng + Giao nhận/Nhập kho + Thanh toán không dùng tiền mặt + Đầu ra tương ứng) và hóa đơn lập trước thời điểm CQT thông báo DN bỏ địa chỉ kinh doanh.",
    "Thời hạn giữ nguyên ý kiến bảo lưu: Ghi rõ nội dung bảo lưu trực tiếp tại Biên bản kiểm tra/thanh tra trước khi ký."
  ],
  "pitfalls": [
    "Cung cấp toàn bộ dữ liệu thô chưa rà soát hoặc trả lời phỏng đoán cảm tính khi đoàn kiểm tra hỏi về các nghiệp vụ phức tạp.",
    "Ký ngay Biên bản kiểm tra mà không đọc kỹ phần số liệu lỗ được chuyển còn lại hoặc phần giải trình bảo lưu ý kiến.",
    "Quên hạch toán điều chỉnh sổ kế toán và bảng theo dõi chuyển lỗ sau khi nhận Quyết định xử lý sau thanh tra."
  ],
  "checklist": [
    "Báo cáo 'Khám sức khỏe thuế' trước thanh tra (Pre-audit Health Check) theo từng niên độ.",
    "Danh mục hồ sơ, sổ sách và file mềm chuẩn hóa sẵn sàng bàn giao theo Quyết định.",
    "Bộ hồ sơ chứng minh giao dịch thực tế cho các hóa đơn đầu vào/chi phí nhạy cảm.",
    "Văn bản giải trình phản biện dự thảo biên bản và bảng cập nhật số liệu sau Quyết định xử lý."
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
