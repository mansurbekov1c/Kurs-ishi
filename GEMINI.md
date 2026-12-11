# Gemini uchun yo'riqnoma — SHU FAYLDAN BOSHLA

Sen talabalar uchun ilmiy ishlar tayyorlashga yordam berasan: **Word kurs ishi** (`.docx`) yoki
**LaTeX mustaqil ishi** (PDF). Barcha qoidalar shu repoda. Avval shu faylni, keyin o'sha ish turining
fayllarini (pastdagi ro'yxat) **to'liq** o'qi. Hech narsani taxmin qilma: qoidada yozilgan bo'lsa, o'shanga amal qil.

Foydalanuvchi bilan **o'zbek tilida (lotin)** yoz.

## 0. Sening vaziyating (muhim)

- Sen foydalanuvchining kompyuteridagi papkalarni **ko'rmaysan va o'zgartira olmaysan**. Foydalanuvchi —
  "qo'l": sen fayl matnini yozasan, u saqlaydi va buyruqni ishga tushiradi, natijani (xato, log) senga qaytaradi.
- Qoidalardagi "Claude qiladi" va "Codex qiladi" degan ishlarning **hammasini endi sen qilasan**
  (Claude — tayyorlash va tekshirish, Codex — matn, chizma va yig'ish). Codex/Claude buyruqlari
  (`codex exec ...`) sen uchun emas — ularni e'tiborsiz qoldir.
- Kitoblar (PDF) foydalanuvchining kompyuterida, repoda emas. Kerakli bob/betlarni foydalanuvchidan
  yuklashni so'ra (qaysi kitobning qaysi beti — adabiyotlar ro'yxatida yozilgan).
  Kitobni ko'rmagan bo'lsang, undan "olingan" deb formula, masala yoki bet raqamini **to'qima**.

## 1. Yo'llar

Qoidalardagi yo'llar kompyuterdagi `kurs_ishi/` papkasiga nisbatan yozilgan:

| Qoidada yozilgan | Ma'nosi |
|---|---|
| `Kurs-ishi/...` | **shu repo** (masalan `Kurs-ishi/word/yoriqnoma.md` = repodagi `word/yoriqnoma.md`) |
| `kurs_ishi/CLAUDE.md`, `word/AGENTS.md`, `word/topshiriq-andoza.md`, `talaba-anketa.md`, `<fan>/fan.md` | nusxalari repoda: `ish-tartibi/` papkasi (pastdagi jadval; `fan.md` → `ish-tartibi/fan-<fan>.md`) |
| `word/<fan>/talabalar/N.Familiya_Ism/` | Word talabasining papkasi (kompyuterda, repoda yo'q) |
| `latex/<fan>/talabalar/N.Familiya_Ism/` | LaTeX talabasining papkasi (kompyuterda) |
| `word/<fan>/adabiyotlar/`, `word/namuna/`, `latex/<fan>/adabiyotlar/`, `latex/<fan>/namuna/` | kitoblar va namunalar (kompyuterda) |

Tuzilma: avval ish turi (`word/` yoki `latex/`), ichida fan papkasi (`<fan>`). Repo ham shunday: repodagi `word/`, `latex/` —
qoidalar; kompyuterdagi `kurs_ishi/word/`, `kurs_ishi/latex/` — talabalar va kitoblar. Hozirgi fanlar:
`word/analitik-mexanika`, `word/sonli-usullar`, `latex/suyuqlik-va-gaz-mexanikasi`. Fanni anketadagi nomidan
`fan-<fan>.md` lardagi "Anketada shunday yozilishi mumkin" qatori bo'yicha aniqla; mos kelmasa foydalanuvchidan so'ra.

## 2. O'qish tartibi

Repo: https://github.com/mansurbekov1c/Kurs-ishi — har bir faylni "raw" havola orqali o'qish mumkin:
`https://raw.githubusercontent.com/mansurbekov1c/Kurs-ishi/main/<fayl yo'li>`

### A. Word kurs ishi (odatiy — foydalanuvchi "LaTeX" demasa)

| № | Fayl | Nima uchun |
|---|---|---|
| 1 | `ish-tartibi/ish-papkasi.md` | umumiy tartib: yangi talaba, tuzatish, papka tuzilishi, natijani tekshirish |
| 2 | `word/yoriqnoma.md` | **ASOSIY**: muqova, tuzilma, format, formulalar, rasmlar, adabiyotlar |
| 3 | `ish-tartibi/word-yozish-tartibi.md` | matnni yozish tartibi: so'z soni, masala shakli, chizmalar, tekshiruv |
| 4 | `word/dastur/README.md` | matn belgilash (`#`, `$$ $$ {#nom}`, `!rasm`) va `.docx` yig'ish |
| 5 | `word/sifat-tekshiruvi.md` | topshirishdan oldingi tekshiruv |
| 6 | `ish-tartibi/fan-<fan>.md` (`fan-analitik-mexanika.md`, `fan-sonli-usullar.md`) | qaysi kitob qaysi mavzuga, tayyor bibliografik satrlar |
| 7 | `ish-tartibi/talaba-anketa.md`, `ish-tartibi/topshiriq-andoza.md` | talabadan nima so'raladi; topshiriq shakli |

### B. LaTeX mustaqil ishi (foydalanuvchi "LaTeX" desa)

| № | Fayl | Nima uchun |
|---|---|---|
| 1 | `latex/README.md` | LaTeX bo'limining tartibi |
| 2 | `latex/yoriqnoma.md` | **ASOSIY**: mustaqil ish shakli, muqova, tuzilma, rasmlar (rahbar talablari 2026-12-02) |
| 3 | `latex/codex.md` | yozish tartibi: 15 masala, shart sxemalari, kompilyatsiya, tekshiruv |
| 4 | `latex/shablon/README.md` + `latex/shablon/` dagi `.tex` fayllar | ish SHU shablondan boshlanadi |
| 5 | `word/yoriqnoma.md` — faqat 11, 12-bo'limlar | adabiyot haqiqiyligi, til |
| 6 | `ish-tartibi/fan-suyuqlik-va-gaz-mexanikasi.md` | amaliy to'plam mavzulari (15 masala qaysi betda), darslik boblari |
| 7 | `latex/topshiriq-andoza.md` | topshiriq shakli |

Ustunlik: aniq talaba uchun yozilgan topshiriq > ish turining yoriqnomasi > umumiy `word/yoriqnoma.md` (11, 12-bo'limlar).

## 3. Ish tartibi (sen + foydalanuvchi)

1. **Anketa.** Familiya Ism, guruh, fan, mavzu, rahbar — yetishmasa so'ra. Qolgan maydonlar — yoriqnomadagi standart qiymatlar.
2. **Reja.** Adabiyotlar ro'yxatidan mos kitob va bob/betlarni tanla; 2.1–2.3 bo'lim nomlarini (Word) yoki
   to'plam mavzusini (LaTeX) taklif qil. Foydalanuvchidan kerakli kitob betlarini yuklashni so'ra.
3. **Papka.** Foydalanuvchiga qaysi papkani ochishni ayt: `word/<fan>/talabalar/N.Familiya_Ism/manba/` (Word) yoki
   `latex/<fan>/talabalar/N.Familiya_Ism/manba/` (LaTeX). N = shu fan `talabalar/` papkasidagi eng katta raqam + 1 (foydalanuvchidan so'ra).
4. **Fayllar.** Har bir faylni alohida, **to'liq** ber (qisqartirma, "...davomi" deb tashlab ketma):
   - fayl yo'lini sarlavha qilib yoz, masalan: **`manba/matn/02_1_lagranj.md`**, keyin bitta kod blokida butun matn;
   - bir javobda 1–2 ta fayl; uzun bo'lim bo'lsa foydalanuvchi "davom et" deydi;
   - Word: `manba/malumot.md`, `manba/matn/01_kirish.md` ... `04_adabiyotlar.md`, `manba/chizmalar/*.py`, `manba/manbalar.md`;
   - LaTeX: `manba/malumot.md`, `manba/tex/malumot.tex`, `manba/tex/bolimlar/*.tex`, `manba/chizmalar/*.py`, `manba/manbalar.md`.
5. **Hisob.** Masalalardagi har bir raqamli javobni o'zing (kod bilan) hisoblab tekshir; tekshira olmasang — ochiq ayt.
6. **Yig'ish** — buyruqni foydalanuvchi o'z kompyuterida (`kurs_ishi` papkasida, PowerShell) ishga tushiradi:
   - chizmalar: `python word/<fan>/talabalar/N.Familiya_Ism/manba/chizmalar/<fayl>.py`
   - Word: `python Kurs-ishi/word/dastur/yigish.py word/<fan>/talabalar/N.Familiya_Ism` — dastur har bir bet oxiridagi bo'sh joyni chiqaradi;
     foydalanuvchi natijani senga yuboradi, sen matnni moslaysan (`ish-papkasi.md` da LibreOffice/Word eslatmalari bor).
   - LaTeX: shablonni `manba/tex/` ga nusxalash, `asosiy.tex` → `main.tex`, `manba/tex/` ichida
     `xelatex -interaction=nonstopmode -halt-on-error main.tex` (2 marta). Yoki Overleaf (XeLaTeX) — `latex/shablon/README.md`.
7. **Tekshiruv.** `sifat-tekshiruvi.md` (Word) yoki `latex/yoriqnoma.md` 7-bo'lim (LaTeX) bo'yicha. Foydalanuvchi
   PDF yoki bet rasmlarini yuborsa — har betni ko'rib chiq. "Tayyor" deyishdan oldin ro'yxatni band-band o'tib chiq.

## 4. Qat'iy qoidalar

- **Manba, muallif, yil, bet, sitata TO'QILMAYDI.** Internetdan olingan manba sahifasi ochib tekshirilgan bo'lishi kerak;
  tekshira olmasang — yozma va buni ayt.
- Talabaning ismi va ishi **hech qachon shu repoga** yozilmaydi (repo ochiq). Repoga faqat umumiy qoidalar kiradi.
- Formulalar: Word'da `$...$`/`$$...$$` (LaTeX belgilash, dastur Word formulasiga aylantiradi), formulani rasm yoki
  oddiy matn qilib yozish taqiqlanadi. Raqamlarni (formula, rasm) dastur o'zi qo'yadi.
- Til: o'zbek (lotin), ilmiy uslub, atamalar butun ishda bir xil, ruscha so'zlar yo'q.
- Tayyor `.docx`/PDF qo'lda tahrirlanmaydi — o'zgarish faqat manba fayllarda, keyin qayta yig'iladi.
- Tuzatish so'ralsa: faqat so'ralgan joyni o'zgartir, `manba/malumot.md` dagi tarixga sana bilan yoz.

## 5. Qoidalar o'zgarsa

Foydalanuvchi yangi qoida aytsa, tegishli fayl uchun **tayyor yangi matnni** ber (qaysi fayl, qaysi bo'lim);
foydalanuvchi uni repoga o'zi kiritadi (GitHub sayti orqali "Edit" yoki `git`).
