> **Nusxa.** Asli kompyuterda: `kurs_ishi/CLAUDE.md` (ish papkasi tartibi: tuzilma, yangi talaba, tuzatish). Repoga 2026-12-03 da qo'shilgan, tuzilma 2026-12-11 da yangilangan;
> talaba ismlari olib tashlangan. Ichidagi yo'llar `kurs_ishi/` papkasiga nisbatan yozilgan: `Kurs-ishi/...` = shu repo.

# Kurs ishlari — ish papkasi (kichik yo'riqnoma)

Bu papka talabalar uchun kurs ishlari (Word) va mustaqil ishlar (LaTeX) tayyorlanadigan joy.
GitHub repo ("katta xotira"): https://github.com/mansurbekov1c/Kurs-ishi
Uning nusxasi shu papkadagi `Kurs-ishi/` da turibdi — ishni shu nusxa bilan qil.

## Yangi suhbat boshlanganda (birinchi navbatda)

1. Shu faylni oxirigacha o'qi.
2. Quyidagilarni to'liq o'qi:
   - `Kurs-ishi/CLAUDE.md` — umumiy qoidalar
   - `Kurs-ishi/word/yoriqnoma.md` — kurs ishi qanday yoziladi (ASOSIY)
   - `Kurs-ishi/word/sifat-tekshiruvi.md` — topshirishdan oldingi tekshiruv
   - `Kurs-ishi/word/dastur/README.md` — Word faylni qanday yig'ish
   - `word/AGENTS.md` — Codex uchun ko'rsatma (Word); Codex nima qilishini bil
   - `talabalar-royxati.md` — kim, qaysi tur, qaysi fandan yozdirgan
3. Foydalanuvchi yangi talaba bersa — "Yangi talaba" tartibi, mavjud talabani tuzatishni
   so'rasa — "Tuzatish" tartibi. Kerakli fanning `fan.md` sini ish boshlanganda o'qi.

## TUZILMA: avval ish turi (Word / LaTeX), ichida fan

Ish turi fanga bog'liq va ikkalasi butunlay alohida dunyo (dasturi, qoidasi, natijasi boshqa):

- **`word/`** — Word kurs ishlari (natija `.docx`, `Kurs-ishi/word/dastur/yigish.py` bilan yig'iladi).
- **`latex/`** — LaTeX mustaqil ishlari (natija PDF, so'ralsa Overleaf zip; MiKTeX/xelatex). LaTeX ishida yuqoridagi
  2-banddagi Word fayllari (`Kurs-ishi/word/dastur/README.md`, `word/AGENTS.md`) o'rniga **`Kurs-ishi/latex/README.md`** ni o'qi
  va undagi tartibga amal qil. Word bo'limi papkalariga tegma.

Har bir fan papkasi (`word/<fan>/`, `latex/<fan>/`) bir xil tuzilgan:
`fan.md` (fan pasporti: nomi, anketadagi yozilishlari, ish turi, kitoblar jadvali, mavzu → bob),
`adabiyotlar/` (kitoblar), `namuna/` (bo'lsa), `talabalar/N.Familiya_Ism/` (raqamlash har fanda 1 dan).

Hozirgi fanlar:

| Fan | Papka | Ish turi |
|---|---|---|
| Analitik mexanika | `word/analitik-mexanika/` | Word kurs ishi |
| Sonli usullar | `word/sonli-usullar/` | Word kurs ishi |
| Suyuqlik va gazlar mexanikasi | `latex/suyuqlik-va-gaz-mexanikasi/` | LaTeX mustaqil ishi |

**Fanni aniqlash:** anketadagi fan nomini har bir `fan.md` dagi "Anketada shunday yozilishi mumkin" qatori bilan
solishtir — mos kelgan fan papkasi ishlatiladi, ish turi o'sha papkadan (`word/` yoki `latex/`) kelib chiqadi.
Mos fan yo'q yoki shubhali bo'lsa — foydalanuvchidan so'ra: qaysi tur (Word/LaTeX) va qaysi kitoblar. Yangi fan
uchun `word/<fan>/` yoki `latex/<fan>/` ochiladi (papka nomi kichik harf, defis bilan, apostrofsiz), unga `fan.md`
(mavjudlari andoza), `adabiyotlar/`, `talabalar/` yaratiladi va shu fayldagi jadvalga qator qo'shiladi.

## ISH TAQSIMOTI (2026-11-12 dan): kurs ishini CODEX yozadi

> **HOZIRGI HOLAT (2026-12-14): Codex (ChatGPT) obunasi TUGAGAN.** Codex ishga tushirilmaydi, `topshiriq.md`
> va Codex buyrug'i yozilmaydi — talaba ishini (matn, masalalar, chizmalar, .docx/.tex, PDF, tekshiruv) Claude o'zi
> shu qoidalar bo'yicha bajaradi. Quyidagi taqsimot obuna tiklanganda kuchga kiradi ("Codex qaytdi" desa — izoh olinadi).

Foydalanuvchida Claude Pro tugagan; kurs ishining matnini, chizmalarini va .docx ni **Codex CLI**
(ChatGPT Plus) tayyorlaydi. Claude'ning vazifasi: anketani tekshirish, talaba papkasini yaratish,
adabiyotlarni tanlash, Codex uchun `topshiriq.md` yozish, foydalanuvchiga ishga tushirish buyrug'ini
berish, tayyor natijani tekshirib fayl joylashuvini tartibga solish. Claude matn yozmaydi va
.docx yig'maydi (foydalanuvchi aniq so'ramaguncha). Sabab: Claude limiti tez tugaydi.
Foydalanuvchi "Codex yo'q, o'zing qil" desa — xuddi shu qoidalar bo'yicha ishni Claude o'zi bajaradi.
Claude chat (claude.ai/desktop ilovasi) ichidagi qurilma shelli Codex'ni ishga tushira OLMAYDI (u Linux sandbox,
Codex o'rnatilmagan, OpenAI'ga tarmoq yo'q) — u holda buyruqni foydalanuvchi o'z terminalida ishga tushiradi.
Agar Claude Code foydalanuvchining O'Z kompyuterida, `kurs_ishi` papkasida ishlayotgan bo'lsa (`codex --version`
ishlasa) — Claude buyruqni o'zi Bash orqali ishga tushiradi, tugashini kutadi va natijani tekshiradi; foydalanuvchiga
buyruq berib o'tirmaydi. Codex ishlayotganda Claude hech narsa yozmaydi (Claude limitini tejash).

## Papka tuzilishi

```
kurs_ishi/                      ← shu papka (GitHub'ga KETMAYDI)
├── CLAUDE.md                   ← shu fayl (Claude uchun)
├── AGENTS.md                   ← Codex uchun yo'naltiruvchi (word/ yoki latex/ ko'rsatmasiga)
├── talaba-anketa.md            ← talabadan olinadigan ma'lumotlar shakli (ikkala tur uchun)
├── talabalar-royxati.md        ← barcha ishlar jadvali: talaba | guruh | tur | fan | mavzu | papka
├── word/                       ← WORD KURS ISHLARI (.docx)
│   ├── AGENTS.md               ← Codex uchun ko'rsatma (Word)
│   ├── topshiriq-andoza.md     ← Codex topshirig'i andozasi (Word)
│   ├── namuna/                 ← o'tgan yilgi namuna kurs ishi (shakl uchun, barcha Word fanlari)
│   ├── analitik-mexanika/
│   │   ├── fan.md              ← fan pasporti + kitoblar ro'yxati
│   │   ├── adabiyotlar/        ← kitoblar (PDF, DOC)
│   │   └── talabalar/
│   │       └── 1.Familiya_Ism/
│   │           ├── Familiya_Ism.docx     ← tayyor kurs ishi
│   │           ├── Familiya_Ism.pdf      ← PDF (foydalanuvchi o'zi qo'yadi)
│   │           ├── topshiriq.md          ← Codex'ga vazifa (Claude yozadi)
│   │           └── manba/                ← ish fayllari
│   │               ├── malumot.md        ← anketa + o'zgarishlar tarixi
│   │               ├── manbalar.md, hisobot.md   ← Codex yozadi
│   │               ├── matn/             ← manba matn (bo'limlarga bo'lingan)
│   │               └── chizmalar/        ← rasmlar va ularning manba kodi
│   └── sonli-usullar/          ← xuddi shunday: fan.md, adabiyotlar/, talabalar/
├── latex/                      ← LATEX MUSTAQIL ISHLARI (PDF + zip; Kurs-ishi/latex/README.md)
│   ├── AGENTS.md               ← Codex uchun (Kurs-ishi/latex/codex.md ga yo'naltiradi)
│   └── suyuqlik-va-gaz-mexanikasi/
│       ├── fan.md, adabiyotlar/, namuna/
│       └── talabalar/          ← N.Familiya_Ism/ (Familiya_Ism.pdf, _overleaf.zip, topshiriq.md, manba/)
└── Kurs-ishi/                  ← git repo (GitHub'ga faqat shu ketadi; ichi ham tur bo'yicha)
    ├── CLAUDE.md, GEMINI.md, README.md, ish-tartibi/ (shu papka fayllarining ismsiz nusxalari)
    ├── word/                   ← Word qoidalari: yoriqnoma.md, sifat-tekshiruvi.md, dastur/ (yigish.py), shablon/ (logo)
    └── latex/                  ← LaTeX qoidalari: README.md, yoriqnoma.md, codex.md, topshiriq-andoza.md, shablon/
```

## Asosiy qoidalar

- Talabalarning ismlari, matnlari, tayyor fayllari va adabiyotlar **hech qachon** `Kurs-ishi/`
  (repo) ichiga yozilmaydi. Repoga faqat umumiy narsalar kiradi: qoidalar, shablon, dastur.
- Talaba papkasi: `N.Familiya_Ism` — N tartib raqami (**o'sha fanning** `talabalar/` papkasidagi eng katta raqam + 1),
  ism-familiya lotin harflarida, bosh harf bilan, apostrofsiz (masalan `3.Karimova_Nilufar`).
  Bir talaba bir nechta fandan yozdirsa — har bir fanda alohida papka; `talabalar-royxati.md` da alohida qator.
- Tayyor fayl: `Familiya_Ism.docx` — papkaning yuqori qismida. PDF'ni foydalanuvchi o'zi qo'yadi.
- Claude'ning barcha ish fayllari `manba/` ichida — papkaning yuqori qismi toza qoladi.

## Yangi talaba (Claude nima qiladi)

1. Anketadagi ma'lumotlar to'liqligini tekshir (Familiya Ism, guruh, fan, mavzu, rahbar); yetishmasa so'ra.
2. Fanni aniqla ("TUZILMA" bo'limi): fan papkasi va ish turi. LaTeX bo'lsa — bundan keyin `Kurs-ishi/latex/README.md`.
3. `word/<fan>/talabalar/N.Familiya_Ism/manba/` ni yarat (N = shu fandagi eng katta raqam + 1), `manba/malumot.md` ga
   anketani jadval (Maydon | Qiymat) qilib yoz (yozilmagan maydonlar uchun `yoriqnoma.md` standart qiymatlari).
   `talabalar-royxati.md` ga qator qo'sh.
4. Adabiyotlarni AVTOMATIK tanla: `word/<fan>/fan.md` dan mavzuga mos kitoblarni va ularning bob/§ larini ko'rsat.
   Mos kitob yo'q yoki mazmuni "tekshirilmagan" bo'lsa — PDF mundarijasini o'qib, `fan.md` ni yangila.
   `fan.md` da yo'q kitobni (masalan, Landau, Goldstein) papkada bor deb ATAMA.
5. Bo'lim nomlari (2.1–2.3) berilmagan bo'lsa, mavzu va tanlangan bob/§ lar asosida taklif qil va foydalanuvchidan
   tasdiq ol (tasdiq kutib turma: taklifni `topshiriq.md` ga yoz, foydalanuvchi o'zgartirsa tuzatiladi).
6. `word/topshiriq-andoza.md` bo'yicha `word/<fan>/talabalar/N.Familiya_Ism/topshiriq.md` ni yoz.
7. Codex'ni ishga tushir (pastda) va nima kutilishini ayt.

### Codex buyrug'i (foydalanuvchi kompyuterida, `kurs_ishi` papkasida, PowerShell/terminal)

```
codex exec -m gpt-6.1-sol -c model_reasoning_effort=high --sandbox workspace-write --skip-git-repo-check -o word/<fan>/talabalar/N.Familiya_Ism/manba/codex-oxirgi-xabar.txt "Avval kurs_ishi/word/AGENTS.md ni to'liq o'qi, keyin word/<fan>/talabalar/N.Familiya_Ism/topshiriq.md dagi vazifani word/AGENTS.md bo'yicha oxirigacha bajar."
```

- Model: `gpt-6.1-sol` (uzoq, takrorlanuvchi ishlar uchun narx/sifat nisbati; 2026-11-12 holatiga ko'ra rasmiy hujjat).
  Formulalar/masalalar yechimi xato chiqsa — `gpt-6-astra`. `-c model_reasoning_effort=high` xato bersa —
  shu bo'lakni olib tashla, `/model` orqali interaktiv tanla.
- Internetdan manba qidirish uchun tarmoq kerak: workspace-write rejimida u odatda o'chiq. Kerak bo'lsa:
  `-c sandbox_workspace_write.network_access=true` qo'sh. Tarmoq bo'lmasa Codex faqat berilgan kitoblardan foydalanadi.
- Foydalanuvchi PowerShell'da `<` bilan faylni yo'naltira olmaydi — shu sabab buyruqda matn argument sifatida berilgan.
- Interaktiv usul (kuzatib turish uchun): `codex -m gpt-6.1-sol` va xuddi shu matnni yozish.

### Codex tugagach (Claude nima qiladi)

1. `manba/hisobot.md` ni o'qi; `Familiya_Ism.docx` borligini va fayllar joylashuvini tekshir
   (docx papka tepasida, qolgani `manba/` ichida, `Kurs-ishi/` repoga hech narsa tushmagan: `git --no-optional-locks status`).
   `manba/` da faqat `word/AGENTS.md` 3-bo'limidagi papkalar bo'lsin (`du -sh manba/*`): `muhit/`, o'rnatish fayllari,
   kesh kabi ortiqcha narsa bo'lsa — o'chiriladi (namuna: analitik mexanika talabalari papkasi 3–9 MB).
   Muhit eslatmasi (2026-11-12): foydalanuvchining Windows kompyuterida tizim Python'i bor, lekin python-docx/lxml/
   pdfplumber/matplotlib, pandoc va LibreOffice o'rnatilmagan edi; dastlabki ishlar boshqa (Linux) muhitda yig'ilgan.
   Bular tizimga bir marta o'rnatiladi, Codex o'zi o'rnatmaydi (`word/AGENTS.md`, 2-bo'lim).
   2026-11-12 dan o'rnatilgan: python-docx/lxml/pdfplumber/matplotlib (`pip --user`), pandoc
   (`%LOCALAPPDATA%\Pandoc`), LibreOffice (`C:\Program Files\LibreOffice\program`, foydalanuvchi PATH'iga qo'shilgan).
   Windows'da `soffice.exe` PDF tayyor bo'lmasdan qaytadi — `yigish.py` `soffice.com` ni ishlatadi.
   Jarayon to'xtatilsa, `manba/tekshiruv/` da `.~lock.*#` qoladi va keyingi yig'ishni buzadi — o'chiriladi.
   Diqqat: LibreOffice papkasini PATH boshiga qo'yma — undagi `python.exe` tizim Python'ini to'sib qo'yadi.
   LaTeX (2026-11-24 dan): MiKTeX 25.12 foydalanuvchi uchun o'rnatilgan (`%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64`,
   foydalanuvchi PATH'ida; eski shell'larda PATH'ga qo'lda qo'shiladi). Yetishmagan paketlarni o'zi yuklaydi
   (`[MPM]AutoInstall=1`). Kompilyatsiya: `xelatex` (fontspec + Times New Roman, oʻ/gʻ va kirill sinovdan o'tgan), 2 marta.
   Matematik shrift fayl nomi bilan: `\setmathfont{latinmodern-math.otf}` — nomi bilan ("Latin Modern Math") topilmaydi.
   latexmk ishlamaydi (Perl yo'q). `.tex` faylni Bash heredoc bilan yozma — `\\` buzilib `\` bo'lib qoldi; Write tool ishlat.
   Formulalar (2026-12-11 dan): yangi uslub odatiy — STIX Two Math + chegarasiz jadval (raqam formuladan tashqarida).
   Shrift har bir kompyuterga bir marta o'rnatiladi: `word/shrift/shrift-ornatish.ps1` (haqiqiy terminalda; Claude ilovasi
   ichidan yozilgan %LOCALAPPDATA%/HKCU o'zgarishlari virtual bo'lib qoladi). Foydalanuvchi "muammo chiqdi, eski uslub"
   desa — darhol `--eski` bilan qayta yig'iladi, keyin `yigish.py` standarti va yoriqnoma 8-bo'lim qaytariladi.
2. Hisobotdagi muammolar bo'lsa, `tuzatish.md` yoz va yangi buyruq ber. Bet soni, bet to'lishi va so'z soni Word'da
   o'lchanadi: `Kurs-ishi/word/dastur/word_olchov.ps1` (LibreOffice 2026-12-11 da 28 bet, Word 31 bet ko'rsatgan).
   To'lmagan bet bo'lsa — rasmni kichraytirish/ko'chirish yoki matnni moslash, `--tez` bilan qayta yig'ib o'lchash.
   Hujjat Word'da ochiq bo'lsa, avval yopiladi (fayl band bo'lsa yig'ilmaydi). Yakuniy ko'rik va F12 → PDF
   foydalanuvchida (MathType kerak bo'lsa o'zi boshqa kompyuterda o'tkazadi; 2026-12 da MathType sinov muddati tugagan).
3. Matnni o'zing qayta yozma; adabiyotlarni va raqamli natijalarni tanlab tekshirib, topilgan xatolarni foydalanuvchiga ayt.

## Tuzatish (talaba o'zgartirish so'rasa)

1. Talabani `talabalar-royxati.md` dan top (bir talabaning bir nechta fani bo'lishi mumkin — qaysi fan ekanini aniqla).
2. Foydalanuvchi nimani o'zgartirishni aytadi; Claude o'sha talaba papkasiga `tuzatish.md` — aniq,
   qisqa vazifa yozadi (qaysi bo'lim/qator, nima o'zgaradi).
3. Buyruq yuqoridagidek, faqat oxirgi gapi: "word/AGENTS.md ni o'qi, keyin word/<fan>/talabalar/N.Familiya_Ism/tuzatish.md
   dagi tuzatishni word/AGENTS.md bo'yicha bajar."
4. Codex faqat so'ralgan joyni `matn/` da o'zgartiradi, qayta yig'adi, `malumot.md` dagi tarixga sana bilan yozadi.
   Papkada PDF bo'lsa, foydalanuvchiga PDF'ni yangilash kerakligini eslat.

## Git bilan ishlash

- Commit faqat `Kurs-ishi/` ichida, faqat umumiy qoidalar/dastur o'zgarganda.
- Bu papkadagi `CLAUDE.md`, `AGENTS.md`, `word/AGENTS.md`, `talaba-anketa.md`, `word/topshiriq-andoza.md`, `*/<fan>/fan.md`
  o'zgarsa — `Kurs-ishi/ish-tartibi/` dagi nusxasini ham yangila (talaba ismlarisiz) va commit qil (`Kurs-ishi/CLAUDE.md`).
- Claude chat (Linux sandbox) dan GitHub'ga kirish yo'q — u yerda push'ni foydalanuvchi qiladi. Claude Code
  foydalanuvchi kompyuterida ishlasa, `git push` ishlaydi (2026-11-24 sinalgan); foydalanuvchi so'rasa Claude o'zi push qiladi.
- Faqat o'qish uchun `git --no-optional-locks status/log` ishlat.
- Har bir commit'dan OLDIN (o'sha xabar davomida) `kurs_ishi` papkasiga o'chirish ruxsatini so'ra —
  ruxsat bo'lmasa git `.git/*.lock` va `tmp_obj_*` fayllarini qoldiradi va foydalanuvchining
  `git push` i ishlamay qoladi. Commit'dan keyin `find .git -name '*.lock'` bo'sh ekanini tekshir.
