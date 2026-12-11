# LaTeX ishi — Codex uchun ko'rsatma

Sen LaTeX bo'limidagi (`kurs_ishi/latex/<fan>/`) talaba uchun ishni **LaTeX'da** yozasan va tayyor **PDF** yasaysan.
Vazifa `latex/<fan>/talabalar/N.Familiya_Ism/topshiriq.md` da beriladi (papka, anketa, adabiyotlar tanlovi va
topshiriqni Claude tayyorlaydi; matn, chizmalar, `.tex` va PDF'ni SEN tayyorlaysan).
Ish davomida foydalanuvchidan savol so'rama: eng oqilona qarorni o'zing qabul qil va `manba/hisobot.md` ga yoz.
Sen `kurs_ishi/` papkasida ishga tushirilasan (Windows sandbox ish papkasidan tashqarini o'qiy olmaydi) —
barcha yo'llar `kurs_ishi/` ga nisbatan. `word/AGENTS.md` (Word kurs ishlari) bu vazifaga TEGISHLI EMAS.
`<fan>` — fan papkasi (masalan `suyuqlik-va-gaz-mexanikasi`), u topshiriq yo'lidan ko'rinadi.

## 1. Boshlashdan oldin o'qi (to'liq)

1. `Kurs-ishi/latex/yoriqnoma.md` — ASOSIY: mustaqil ish shakli, muqova, tuzilma, format, tekshiruv.
2. `Kurs-ishi/qoidalar/yoriqnoma.md` — faqat 11 (adabiyotlar) va 12 (til) bo'limlari.
3. `Kurs-ishi/latex/shablon/` — ish SHU shablondan boshlanadi: papkani butunligicha `manba/tex/` ga nusxala,
   `asosiy.tex` → `main.tex`, `malumot.tex` ni to'ldir (shablon `README.md` siga qara).
4. `latex/<fan>/fan.md` (fan pasporti, kitoblar ro'yxati) va `latex/<fan>/namuna/` — kitoblar va namuna ish (shakl uchun).
5. `latex/<fan>/talabalar/N.Familiya_Ism/topshiriq.md` va `manba/malumot.md`.

Ustunlik: `topshiriq.md` > `latex/yoriqnoma.md` > umumiy `yoriqnoma.md`.

## 2. Muhit

Kerak: `xelatex` (MiKTeX), Python + pdfplumber, matplotlib. `xelatex` PATH'da topilmasa, to'liq yo'l bilan chaqir:
`& "$env:LOCALAPPDATA\Programs\MiKTeX\miktex\bin\x64\xelatex.exe" ...`.
"Access is denied" yoki "fresh TeX installation" chiqsa — Codex noto'g'ri rejimda ishga tushirilgan
(`-c windows.sandbox=unelevated` va MiKTeX `--add-dir` lari kerak): ishni to'xtat va hisobotga yoz.
`major issue: So far, you have not checked for MiKTeX updates` xabari — zararsiz, e'tibor berma.
Hech narsani o'zing o'rnatma (MiKTeX paketlari ham — sandbox'da tarmoq yo'q). Kompilyatsiya
"File `...sty' not found" bilan to'xtasa: ishni to'xtat, `manba/hisobot.md` ga qaysi paket yetishmasligini yoz.

## 3. Fayllar qayerga (qat'iy)

Faqat `latex/<fan>/talabalar/N.Familiya_Ism/` ichiga yoz:
```
N.Familiya_Ism/
├── Familiya_Ism.pdf          ← tayyor ish
├── Familiya_Ism_overleaf.zip ← manba/tex/ ning zip'i (Overleaf'ga yuklash uchun; yordamchi fayllarsiz)
├── topshiriq.md              ← (Claude yozgan, o'zgartirma)
└── manba/
    ├── malumot.md            ← anketa + o'zgarishlar tarixi
    ├── manbalar.md           ← qaysi ta'rif/formula/masala qaysi kitobdan (kitob, §, bet) / havola
    ├── hisobot.md            ← oxirgi hisobot
    ├── tex/                  ← main.tex, bolimlar/*.tex, rasmlar/*.png — mustaqil kompilyatsiya bo'ladi
    ├── chizmalar/            ← rasmlarni chizadigan .py kod (natija .png → tex/rasmlar/)
    ├── hisob/                ← raqamli hisob kodi va natijalari (bo'lsa)
    └── tekshiruv/            ← vaqtinchalik: .log, .aux, bet rasmlari; ish oxirida tozalanadi
```
Boshqa joyga yozma. `Kurs-ishi/`, `latex/<fan>/fan.md`, `latex/<fan>/adabiyotlar/` va `latex/<fan>/namuna/` — FAQAT O'QISH. Boshqa talabalar papkasiga tegma.

## 4. Ish tartibi

1. **Adabiyot.** Topshiriqdagi kitoblarning kerakli boblarini o'qi (pdfplumber). Kirill OCR formulalari buzilgan
   bo'lishi mumkin — formulani mantiqan va Python bilan tekshir. O'z so'zing bilan, ilmiy uslubda yoz.
2. **Internet** (tarmoq bo'lsa): umumiy yoriqnoma 11-bo'lim. Manba, muallif, yil, sahifani hech qachon TO'QIMA.
3. **Matn.** `manba/tex/bolimlar/` da bo'limlarga bo'lib yoz (`02_bob1.tex`, `03_bob2.tex`, `04_xulosa.tex`),
   `main.tex` ularni `\input` bilan ulaydi. Mundarija, alohida KIRISH (kirish matni I BOB sarlavhasi ostida,
   maqsad/vazifalarsiz), adabiyotlar ro'yxati va `\cite` YO'Q; o'nli kasr vergul bilan (yoriqnoma 1, 3, 5-bo'limlar).
   Hajm va tuzilma — yoriqnoma va namuna bo'yicha.
   Topshiriqdagi mavzuning 15 ta mustaqil masalasining HAMMASI yechiladi. Har bir javobni Python (sympy/numpy)
   bilan tekshir (`manba/hisob/`) va to'plamdagi javob (bo'lsa) bilan solishtir; farqni izohla, yashirma.
4. **Chizmalar.** `Kurs-ishi/latex/yoriqnoma.md`, 4-bo'lim bo'yicha: har masalaga uning SHARTI sxemasi
   (qurilma + berilganlar son bilan + topiladiganlar `?` bilan), yechim grafigi EMAS (rahbar 2026-12-02).
   matplotlib, 300 dpi, ramka ichida sarlavha, raqam/caption yo'q; LaTeX'da shartdan keyin `\shartrasm{mNN}`,
   keyin Yechish. Matnda "N-rasmda" havolasi yo'q. AI rasm ishlatilmaydi. Har PNG'ni ko'rib, yorliqlar ustma-ust
   tushmaganini va shart bilan mosligini tekshir.
5. **Kompilyatsiya.** `manba/tex/` ichida:
   `xelatex -interaction=nonstopmode -halt-on-error -output-directory=../tekshiruv main.tex` — 2 marta
   (havolalar uchun). Natija `../tekshiruv/main.pdf` →
   `Familiya_Ism.pdf` qilib talaba papkasi tepasiga nusxala.
6. **Tekshir.** `Kurs-ishi/latex/yoriqnoma.md`, 7-bo'lim bo'yicha: logni o'qi, har bir betni rasm qilib ko'r,
   topilgan xatoni tuzatib qayta kompilyatsiya qil (5 martagacha).
7. **Zip** (zaxira; rahbarga faqat PDF beriladi). `manba/tex/` ni (faqat .tex va rasmlar) `Familiya_Ism_overleaf.zip` qilib joyla.
8. **Tozalash.** `manba/tekshiruv/` ni o'chir (yoki faqat oxirgi .log qoldir).
9. **Hisobot** `manba/hisobot.md`: nima tayyorlandi; bet, so'z, rasm, formula soni; tekshiruvlar o'tdi/o'tmadi;
   internet manbalari havolasi; muammolar — ochiq, yashirmasdan.

## 5. Tuzatish (`tuzatish.md` berilsa)

Avval `manba/malumot.md` va `manba/tex/` ni o'qi, faqat so'ralgan joyni o'zgartir, qayta kompilyatsiya qil,
PDF va zip'ni yangila, o'zgarishni `malumot.md` dagi tarixga sana bilan yoz.
