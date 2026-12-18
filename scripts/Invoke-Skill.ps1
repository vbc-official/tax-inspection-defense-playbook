<#
.SYNOPSIS
PowerShell runner for standalone skill repository tax-inspection-defense-playbook.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal', 'Playbook')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/tax-inspection-defense-playbook'
)

$ErrorActionPreference = 'Stop'
$SkillId = '050'
$SkillSlug = 'tax-inspection-defense-playbook'
$RepoUrl = 'https://github.com/vbc-official/tax-inspection-defense-playbook.git'

$RequiredInputs = @(
    @{ Field = 'Quyết định thanh tra/kiểm tra'; Detail = 'Phạm vi niên độ (ví dụ 2022 - 2025), sắc thuế kiểm tra, thời hạn làm việc và thành phần đoàn.' },
    @{ Field = 'Bộ hồ sơ thuế & BCTC các năm'; Detail = 'Toàn bộ tờ khai thuế, BCTC, sổ cái, sổ chi tiết (file mềm Excel và bản cứng đã ký đóng dấu).' },
    @{ Field = 'Hợp đồng & chứng từ gốc'; Detail = 'Hợp đồng kinh tế, biên bản nghiệm thu, hóa đơn đầu ra/vào, chứng từ thanh toán ngân hàng, hồ sơ lương thưởng.' },
    @{ Field = 'Báo cáo rà soát rủi ro nội bộ'; Detail = 'Danh sách các điểm yếu tiềm ẩn (hóa đơn nhà cung cấp bỏ trốn, chi phí tiền mặt >= 5tr/20tr, chênh lệch doanh thu).' }
)
$Checklist = @(
    'Báo cáo ''Khám sức khỏe thuế'' trước thanh tra (Pre-audit Health Check) theo từng niên độ.',
    'Danh mục hồ sơ, sổ sách và file mềm chuẩn hóa sẵn sàng bàn giao theo Quyết định.',
    'Bộ hồ sơ chứng minh giao dịch thực tế cho các hóa đơn đầu vào/chi phí nhạy cảm.',
    'Văn bản giải trình phản biện dự thảo biên bản và bảng cập nhật số liệu sau Quyết định xử lý.'
)

$WorkflowSteps = @(
    @{ Step = 'Rà soát rủi ro và tự khai bổ sung trước ngày công bố Quyết định'; Actions = @('Nếu chưa có Quyết định thanh tra/kiểm tra: rà soát toàn bộ hóa đơn rủi ro, chi phí thiếu chứng từ để lập 01/KHBS tự nguyện (được miễn phạt 20% khai sai).', 'Nếu đã nhận Quyết định: chuẩn bị phòng làm việc riêng, cử đầu mối phát ngôn duy nhất (Kế toán trưởng/Giám đốc tài chính) làm việc với đoàn.') },
    @{ Step = 'Đóng gói dữ liệu sổ sách và chứng từ theo yêu cầu đoàn'; Actions = @('Chuẩn bị dữ liệu file mềm (Sổ nhật ký chung, Sổ chi tiết các TK, Bảng tổng hợp công nợ, Bảng khấu hao, Bảng lương) sạch sẽ, nhất quán.', 'Sắp xếp chứng từ giấy theo tháng/quý khớp với số thứ tự bút toán; chỉ cung cấp đúng tài liệu thuộc phạm vi niên độ trong Quyết định.') },
    @{ Step = 'Chuẩn bị hồ sơ bảo vệ cho 5 chuyên đề thường bị xuất toán nhất'; Actions = @('Chuyên đề 1 (Hóa đơn đầu vào của DN bỏ địa chỉ KD): chuẩn bị bộ chứng minh giao dịch thực tế (hợp đồng, phiếu nhập kho, vận chuyển, ủy nhiệm chi, hàng hóa đã bán ra/sử dụng).', 'Chuyên đề 2 (Doanh thu & Thời điểm xuất HĐ): đối chiếu 3 chiều, giải trình các khoản đặt cọc, hàng khuyến mãi hoặc nghiệm thu theo giai đoạn.', 'Chuyên đề 3 (Chi phí nhân công & B4): cung cấp đầy đủ HĐLĐ, quy chế lương thưởng, bảng chấm công, chứng từ chi trả và bảng kê B4.') },
    @{ Step = 'Đối thoại kỹ thuật và xử lý Dự thảo Biên bản kiểm tra'; Actions = @('Ghi chép đầy đủ biên bản làm việc hàng ngày; yêu cầu đoàn trích dẫn rõ căn cứ pháp lý (Điều, Khoản, Nghị định/Thông tư) cho từng khoản dự kiến truy thu.', 'Nếu không đồng ý với một số nội dung trong Dự thảo Biên bản, chuẩn bị văn bản giải trình kèm bằng chứng thực tế để bảo lưu ý kiến hoặc đề nghị xem xét lại trước khi ký.') },
    @{ Step = 'Thực hiện Quyết định xử lý sau thanh tra và điều chỉnh sổ sách'; Actions = @('Nộp đầy đủ tiền thuế truy thu, tiền phạt (20%) và tiền chậm nộp (0,03%/ngày) theo Quyết định xử lý vi phạm hành chính đúng hạn (hoặc làm thủ tục khiếu nại nếu có căn cứ pháp lý vững chắc).', 'Cập nhật ngay số lỗ giảm trừ (nếu có) và số thuế GTGT được khấu trừ điều chỉnh trên sổ sách và tờ khai kỳ hiện tại.') }
)
$Rules = @(
    'Mức phạt hành vi khai sai dẫn đến thiếu số thuế phải nộp: 20% trên số thuế truy thu + Tiền chậm nộp 0,03%/ngày.',
    'Nguyên tắc bảo vệ hóa đơn rủi ro: Phải chứng minh giao dịch là có thật (Hợp đồng + Giao nhận/Nhập kho + Thanh toán không dùng tiền mặt + Đầu ra tương ứng) và hóa đơn lập trước thời điểm CQT thông báo DN bỏ địa chỉ kinh doanh.',
    'Thời hạn giữ nguyên ý kiến bảo lưu: Ghi rõ nội dung bảo lưu trực tiếp tại Biên bản kiểm tra/thanh tra trước khi ký.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Chuẩn bị hồ sơ giải trình và bảo vệ số liệu khi thanh tra kiểm tra thuế'
            Category = 'Thuế & Kế toán Doanh nghiệp 2026'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Playbook' {
        Write-Output "Playbook for $SkillSlug ($SkillId)"
        for ($i = 0; $i -lt $WorkflowSteps.Count; $i++) {
            Write-Output ("{0}. {1}" -f ($i + 1), $WorkflowSteps[$i].Step)
            foreach ($act in $WorkflowSteps[$i].Actions) { Write-Output "   - $act" }
        }
        Write-Output "Rules:"
        foreach ($r in $Rules) { Write-Output "  * $r" }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
