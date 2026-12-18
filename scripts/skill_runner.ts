import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
