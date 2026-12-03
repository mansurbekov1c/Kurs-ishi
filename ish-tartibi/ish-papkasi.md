> **Nusxa.** Asli kompyuterda: `kurs_ishi/CLAUDE.md (ish papkasi tartibi: yangi talaba, tuzatish, papka tuzilishi)`. Repoga 2026-12-03 da qo'shilgan, talaba ismlari olib tashlangan.
> Ichidagi yo'llar `kurs_ishi/` papkasiga nisbatan yozilgan: `Kurs-ishi/...` = shu repo.

# Kurs ishlari — ish papkasi (kichik yo'riqnoma)

Bu papka talabalar uchun kurs ishlari tayyorlanadigan joy.
GitHub repo ("katta xotira"): https://github.com/mansurbekov1c/Kurs-ishi
Uning nusxasi shu papkadagi `Kurs-ishi/` da turibdi — ishni shu nusxa bilan qil.

## Yangi suhbat boshlanganda (birinchi navbatda)

1. Shu faylni oxirigacha o'qi.
2. Quyidagilarni to'liq o'qi:
   - `Kurs-ishi/CLAUDE.md` — umumiy qoidalar
   - `Kurs-ishi/qoidalar/yoriqnoma.md` — kurs ishi qanday yoziladi (ASOSIY)
   - `Kurs-ishi/qoidalar/sifat-tekshiruvi.md` — topshirishdan oldingi tekshiruv
   - `Kurs-ishi/dastur/README.md` — Word faylni qanday yig'ish
   - `AGENTS.md` (shu papkada) — Codex uchun ko'rsatma; Codex nima qilishini bil
   - `materiallar/adabiyotlar-royxati.md` — qaysi kitob qaysi mavzuga mos
3. Foydalanuvchi yangi talaba bersa — "Yangi talaba" tartibi, mavjud talabani tuzatishni
   so'rasa — "Tuzatish" tartibi.

## IKKI BO'LIM: Word yoki LaTeX

- **Word kurs ishi** (odatiy) — shu faylning qolgan qismi: `materiallar/`, `talabalar/`, natija `.docx`.
- **LaTeX ishi** — foydalanuvchi "LaTeX" desa. Butunlay alohida bo'lim: `latex/` papkasi (o'z adabiyotlari,
  namunasi, talabalari — raqamlash 1 dan), natija PDF + Overleaf zip. Yuqoridagi 2-banddagi Word fayllari
  (`dastur/README.md`, `AGENTS.md`, `materiallar/adabiyotlar-royxati.md`) o'rniga
  **`Kurs-ishi/latex/README.md`** ni o'qi va undagi tartibga amal qil. Word bo'limi papkalariga tegma.

## ISH TAQSIMOTI (2026-11-12 dan): kurs ishini CODEX yozadi

Foydalanuvchida Claude Pro tugagan; kurs ishining matnini, chizmalarini va .docx ni **Codex CLI**
(ChatGPT Plus) tayyorlaydi. Claude'ning vazifasi: anketani tekshirish, talaba papkasini yaratish,
adabiyotlarni tanlash, Codex uchun `topshiriq.md` yozish, foydalanuvchiga ishga tushirish buyrug'ini
berish, tayyor natijani tekshirib fayl joylashuvini tartibga solish. Claude matn yozmaydi va
.docx yig'maydi (foydalanuvchi aniq so'ramaguncha). Sabab: Claude limiti tez tugaydi.
Claude chat (claude.ai/desktop ilovasi) ichidagi qurilma shelli Codex'ni ishga tushira OLMAYDI (u Linux sandbox,
Codex o'rnatilmagan, OpenAI'ga tarmoq yo'q) — u holda buyruqni foydalanuvchi o'z terminalida ishga tushiradi.
Agar Claude Code foydalanuvchining O'Z kompyuterida, `kurs_ishi` papkasida ishlayotgan bo'lsa (`codex --version`
ishlasa) — Claude buyruqni o'zi Bash orqali ishga tushiradi, tugashini kutadi va natijani tekshiradi; foydalanuvchiga
buyruq berib o'tirmaydi. Codex ishlayotganda Claude hech narsa yozmaydi (Claude limitini tejash).

## Papka tuzilishi

```
kurs_ishi/                      ← shu papka (GitHub'ga KETMAYDI)
├── CLAUDE.md                   ← shu fayl (Claude uchun)
├── AGENTS.md                   ← Codex uchun ko'rsatma
├── talaba-anketa.md            ← talabadan olinadigan ma'lumotlar shakli
├── topshiriq-andoza.md         ← Codex topshirig'i andozasi
├── materiallar/
│   ├── adabiyotlar-royxati.md  ← kitoblar ro'yxati, mazmuni, bibliografik satrlar
│   ├── namuna/                 ← o'tgan yilgi namuna kurs ishi
│   ├── adabiyotlar/            ← analitik mexanika kitoblari (PDF, DOC)
│   └── adabiyotlar2/           ← hisoblash usullari kitoblari (PDF)
├── talabalar/
│   ├── 1.Familiya_Ism/          ← har bir talaba uchun raqamlangan papka
│   │   ├── Familiya_Ism.docx        ← tayyor kurs ishi
│   │   ├── Familiya_Ism.pdf         ← PDF (foydalanuvchi o'zi qo'yadi)
│   │   ├── topshiriq.md             ← Codex'ga vazifa (Claude yozadi)
│   │   └── manba/                   ← ish fayllari
│   │       ├── malumot.md           ← anketa + o'zgarishlar tarixi
│   │       ├── manbalar.md, hisobot.md   ← Codex yozadi
│   │       ├── matn/                ← manba matn (bo'limlarga bo'lingan)
│   │       └── chizmalar/           ← rasmlar va ularning manba kodi
│   └── 2.Familiya_Ism/
├── latex/                      ← LaTeX ishlari bo'limi (alohida; Kurs-ishi/latex/README.md)
│   ├── AGENTS.md               ← Codex uchun (Kurs-ishi/latex/codex.md ga yo'naltiradi)
│   ├── materiallar/            ← adabiyotlar-royxati.md, adabiyotlar/, namuna/
│   └── talabalar/              ← N.Familiya_Ism/ (Familiya_Ism.pdf, _overleaf.zip, topshiriq.md, manba/)
└── Kurs-ishi/                  ← git repo (GitHub'ga faqat shu ketadi)
    ├── CLAUDE.md, qoidalar/, shablon/ (logo), dastur/
    └── latex/                  ← LaTeX qoidalari, Codex ko'rsatmasi, topshiriq andozasi, shablon
```

## Asosiy qoidalar

- Talabalarning ismlari, matnlari, tayyor fayllari va adabiyotlar **hech qachon** `Kurs-ishi/`
  (repo) ichiga yozilmaydi. Repoga faqat umumiy narsalar kiradi: qoidalar, shablon, dastur.
- Talaba papkasi: `N.Familiya_Ism` — N tartib raqami (mavjud papkalardagi eng katta raqam + 1),
  ism-familiya lotin harflarida, bosh harf bilan, apostrofsiz (masalan `3.Karimova_Nilufar`).
- Tayyor fayl: `Familiya_Ism.docx` — papkaning yuqori qismida. PDF'ni foydalanuvchi o'zi qo'yadi.
- Claude'ning barcha ish fayllari `manba/` ichida — papkaning yuqori qismi toza qoladi.

## Yangi talaba (Claude nima qiladi)

1. Anketadagi ma'lumotlar to'liqligini tekshir (Familiya Ism, guruh, fan, mavzu, rahbar); yetishmasa so'ra.
2. `talabalar/N.Familiya_Ism/manba/` ni yarat (N = mavjud eng katta raqam + 1), `manba/malumot.md` ga
   anketani jadval (Maydon | Qiymat) qilib yoz (yozilmagan maydonlar uchun `yoriqnoma.md` standart qiymatlari).
3. Adabiyotlarni AVTOMATIK tanla: `materiallar/adabiyotlar-royxati.md` dan fanga va mavzuga mos kitoblarni
   va ularning bob/§ larini ko'rsat. Mos kitob yo'q yoki mazmuni "tekshirilmagan" bo'lsa — PDF mundarijasini
   o'qib, ro'yxat faylini yangila. Ro'yxatda yo'q kitobni (masalan, Landau, Goldstein) papkada bor deb ATAMA.
4. Bo'lim nomlari (2.1–2.3) berilmagan bo'lsa, mavzu va tanlangan bob/§ lar asosida taklif qil va foydalanuvchidan
   tasdiq ol (tasdiq kutib turma: taklifni `topshiriq.md` ga yoz, foydalanuvchi o'zgartirsa tuzatiladi).
5. `topshiriq-andoza.md` bo'yicha `talabalar/N.Familiya_Ism/topshiriq.md` ni yoz.
6. Foydalanuvchiga Codex ishga tushirish buyrug'ini ber (pastda) va nima kutilishini ayt.

### Codex buyrug'i (foydalanuvchi kompyuterida, `kurs_ishi` papkasida, PowerShell/terminal)

```
codex exec -m gpt-6.1-sol -c model_reasoning_effort=high --sandbox workspace-write --skip-git-repo-check -o talabalar/N.Familiya_Ism/manba/codex-oxirgi-xabar.txt "Avval kurs_ishi/AGENTS.md ni to'liq o'qi, keyin talabalar/N.Familiya_Ism/topshiriq.md dagi vazifani AGENTS.md bo'yicha oxirigacha bajar."
```

- Model: `gpt-6.1-sol` (uzoq, takrorlanuvchi ishlar uchun narx/sifat nisbati; 2026-11-12 holatiga ko'ra rasmiy hujjat).
  Formulalar/masalalar yechimi xato chiqsa — `gpt-6-astra`. `-c model_reasoning_effort=high` xato bersa —
  shu bo'lakni olib tashla, `/model` orqali interaktiv tanla.
- Internetdan manba qidirish uchun tarmoq kerak: workspace-write rejimida u odatda o'chiq. Kerak bo'lsa:
  `-c sandbox_workspace_write.network_access=true` qo'sh. Tarmoq bo'lmasa Codex faqat berilgan kitoblardan foydalanadi.
- Foydalanuvchi PowerShell'da `<` bilan faylni yo'naltira olmaydi — shu sabab buyruqda matn argument sifatida berilgan.
- Interaktiv usul (kuzatib turish uchun): `codex -m gpt-6.1-sol` va xuddi shu matnni yozish.

### Codex tugagach (Claude nima qiladi)

1. `talabalar/N.Familiya_Ism/manba/hisobot.md` ni o'qi; `Familiya_Ism.docx` borligini va fayllar joylashuvini tekshir
   (docx papka tepasida, qolgani `manba/` ichida, `Kurs-ishi/` repoga hech narsa tushmagan: `git --no-optional-locks status`).
   `manba/` da faqat AGENTS.md 3-bo'limidagi papkalar bo'lsin (`du -sh manba/*`): `muhit/`, o'rnatish fayllari,
   kesh kabi ortiqcha narsa bo'lsa — o'chiriladi (namuna: 1–6-talabalar papkasi 3–9 MB).
   Muhit eslatmasi (2026-11-12): foydalanuvchining Windows kompyuterida tizim Python'i bor, lekin python-docx/lxml/
   pdfplumber/matplotlib, pandoc va LibreOffice o'rnatilmagan edi; 1–6-talabalar boshqa (Linux) muhitda yig'ilgan.
   Bular tizimga bir marta o'rnatiladi, Codex o'zi o'rnatmaydi (AGENTS.md, 2-bo'lim).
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
2. Hisobotdagi muammolar bo'lsa, `tuzatish.md` yoz va yangi buyruq ber. Bet to'lishi va formulalarni foydalanuvchi
   Word'da tekshiradi (MathType'ga o'zi o'tkazadi).
3. Matnni o'zing qayta yozma; adabiyotlarni va raqamli natijalarni tanlab tekshirib, topilgan xatolarni foydalanuvchiga ayt.

## Tuzatish (talaba o'zgartirish so'rasa)

1. Foydalanuvchi nimani o'zgartirishni aytadi; Claude `talabalar/N.Familiya_Ism/tuzatish.md` ga aniq,
   qisqa vazifa yozadi (qaysi bo'lim/qator, nima o'zgaradi).
2. Buyruq yuqoridagidek, faqat oxirgi gapi: "AGENTS.md ni o'qi, keyin talabalar/N.Familiya_Ism/tuzatish.md dagi
   tuzatishni AGENTS.md bo'yicha bajar."
3. Codex faqat so'ralgan joyni `matn/` da o'zgartiradi, qayta yig'adi, `malumot.md` dagi tarixga sana bilan yozadi.
   Papkada PDF bo'lsa, foydalanuvchiga PDF'ni yangilash kerakligini eslat.

## Git bilan ishlash

- Commit faqat `Kurs-ishi/` ichida, faqat umumiy qoidalar/dastur o'zgarganda.
- Claude chat (Linux sandbox) dan GitHub'ga kirish yo'q — u yerda push'ni foydalanuvchi qiladi. Claude Code
  foydalanuvchi kompyuterida ishlasa, `git push` ishlaydi (2026-11-24 sinalgan); foydalanuvchi so'rasa Claude o'zi push qiladi.
- Faqat o'qish uchun `git --no-optional-locks status/log` ishlat.
- Har bir commit'dan OLDIN (o'sha xabar davomida) `kurs_ishi` papkasiga o'chirish ruxsatini so'ra —
  ruxsat bo'lmasa git `.git/*.lock` va `tmp_obj_*` fayllarini qoldiradi va foydalanuvchining
  `git push` i ishlamay qoladi. Commit'dan keyin `find .git -name '*.lock'` bo'sh ekanini tekshir.
