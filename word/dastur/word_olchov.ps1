# Word'dagi haqiqiy bet joylashuvini o'lchaydi (LibreOffice PDF'i Word'dan farq qiladi).
# Ishlatish:  powershell -ExecutionPolicy Bypass -File word_olchov.ps1 "<to'liq yo'l>\Familiya_Ism.docx"
# Word ochiq bo'lishi kerak (hujjat o'zi yopiq bo'lsin). Fayl faqat o'qish uchun ochiladi va saqlanmay yopiladi.
# Har bet oxirgi belgisining yuqoridan masofasi (pt) chiqadi: ~745+ = bet to'la; kichik qiymat = bet to'lmagan.
$w = [Runtime.InteropServices.Marshal]::GetActiveObject('Word.Application')
$d = $w.Documents.Open($args[0], $false, $true, $false)
$d.Repaginate()
$n = $d.ComputeStatistics(2)
"betlar: $n  so'zlar: $($d.ComputeStatistics(0))"
for ($p = 1; $p -lt $n; $p++) {
  $s = $d.GoTo(1, 1, $p + 1).Start
  $pos = [math]::Round($d.Range($s - 1, $s - 1).Information(6), 0)
  $t = $d.Range($s, [math]::Min($s + 50, $d.Content.End)).Text -replace "[\r\n\a\x07]", " "
  if ($pos -lt 735) { "{0,3}: y={1,4}  <-- TO'LMAGAN, keyingi bet: {2}" -f $p, $pos, $t } else { "{0,3}: y={1,4}" -f $p, $pos }
}
$d.Close($false)
