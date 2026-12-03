# LaTeX ishi — yo'riqnoma (MUSTAQIL ISH)

LaTeX bo'limi Word kurs ishlaridan alohida: o'z adabiyotlari, namunasi va talabalari bor
(`kurs_ishi/latex/`). Natija — **PDF** (XeLaTeX) va Overleaf'ga yuklasa bo'ladigan `.tex` manba.
Rahbarga **faqat PDF** beriladi; Overleaf zip — zaxira (so'ralsa beriladi, tuzatishlar uchun saqlanadi).
Bu qoidalar birinchi namuna ("Tezlik potensiali" mustaqil ishi, `latex/materiallar/namuna/`, 2026-11-24 o'lchangan)
asosida yozilgan va rahbar talablari bilan 2026-11-28 da yangilangan (muqova tartibi, KIRISH sarlavhasi,
adabiyotlar ro'yxati yo'q, rasmlar). **2026-12-02:** rahbar izohlari va o'qituvchi QABUL QILGAN namuna
("Gidrostatik bosim" mustaqil ishi, `latex/materiallar/namuna/`) bo'yicha yana yangilandi: mundarija yo'q,
alohida kirish yo'q, rasmlar = masala SHARTI sxemasi, tartib shart → rasm → yechim, o'nli vergul.
Uslub (rasmlar ko'rinishi) uchun asosiy namuna — "Gidrostatik bosim" (qabul qilingan). Namuna bilan farq qilsa, SHU fayl ustun.
Bu yerda yozilmagan mazmun qoidalari (til, ilmiy uslub, adabiyotlar haqiqiyligi) — umumiy
`qoidalar/yoriqnoma.md` (11, 12-bo'limlar) dan olinadi. Muqova, format va tuzilma — FAQAT shu fayldan.

## 0. Ish turi

- **Mustaqil ish** (kurs ishi emas). Fan: "Suyuqlik va gazlar mexanikasi" (boshqa fan kelsa — shu shakl saqlanadi).
- Mazmun yadrosi: kafedraning amaliy to'plamidagi (`3_mex (1).pdf`) bitta mavzu — uning nazariyasi
  va **o'sha mavzudagi 15 ta "mustaqil ishlash uchun masala"ning hammasi** yechiladi.
- Hajm: **16–20 bet** (namuna 18 bet).

## 1. Sahifa va shrift (namunadan o'lchangan)

| Parametr | Qiymat |
|---|---|
| Qog'oz | A4 |
| Hoshiyalar | chap 3 sm, o'ng 1,5 sm, yuqori 2 sm, past 2 sm |
| Shrift | CMU Serif (`fontspec`), asosiy matn **12 pt**; formulalar Computer Modern |
| Qator oralig'i | 1,5 (`setspace`, `\onehalfspacing`; 12 pt da qatorlar orasi ~18 pt) |
| Xatboshi | 1,25 sm, birinchi xatboshi ham chekinadi (`indentfirst`) |
| Tekislash | ikki tomonlama |
| Sahifa raqami | pastda, markazda; muqovada ko'rinmaydi, lekin sanaladi (I BOB = 2-bet) |
| O'nli kasr | **vergul**: `2,4 m`, `0,62` (namunadagidek); preambulada `\usepackage{icomma}`, formulada `$h=2,4\,\mathrm m$` |
| Header | yo'q |
| Tutuq belgisi | butun ishda bitta: ’ (U+2019), namunadagidek — `O’zbekiston`, `ko’rinishda` |

## 2. Muqova (1-bet, raqamsiz)

Yuqoridan pastga:
1. Markazda, qalin, bosh harflarda (har biri alohida qatorda, orasida bo'sh joy):
   `O’ZBEKISTON RESPUBLIKASI TA’LIM VA ILM FAN VAZIRLIGI`
   `ABU RAYXON BERUNIY NOMIDAGI URGANCH DAVLAT UNIVERSITETI`
   `FIZIKA-MATEMATIKA FAKULTETI`
   `“MEXANIKA VA MATEMATIK INJINIRING” KAFEDRASI`
2. **Kafedradan keyin darhol** (rahbar talabi, 2026-11-26), o'ng yarmida (blok o'ng tomonda, matn chapga tekis):
   `Bajardi: [guruh]-[yo'nalish] – guruh talabasi` / `[Familiya Ism]`,
   pastroqda `Tekshirdi: [Rahbar]`.
3. Markazda, kursiv: `[Fan nomi] fanidan` (masalan, "Suyuqlik va gazlar mexanikasi fanidan").
4. Markazda, katta (~20 pt): `MUSTAQIL ISH`.
5. Chapda: `Mavzu:` (qalin) + mavzu nomi (tagiga chizilgan).
6. Betning pastida, markazda: `Urganch – [Yil]`.
(Namunada Bajardi bloki Mavzu'dan keyin edi — rahbar uni fan nomidan oldinga ko'chirtirdi.)
Logo YO'Q (namunada yo'q).

Standart qiymatlar (anketada boshqacha bo'lmasa): fakultet — Fizika-matematika; kafedra —
"Mexanika va matematik injiniring"; yo'nalish — "mexanika va matematik modellashtirish"; yil — joriy.

## 3. Tuzilma

```
I BOB. [MAVZU] NAZARIYASI                   ← 2-betdan; sarlavha ostida avval kirish matni (2–3 xatboshi),
   1.1. ...   1.2. ...   1.3. ...              keyin bo'limlar; jami 3–5 bet
II BOB. MASALALAR YECHIMI
   2.1. Masalalar yechimlari                ← 15 masala, ~9–11 bet
   2.2. Natijalar jamlanmasi                ← javoblar jadvali
XULOSA                                      ← ~1 bet (ish shu bilan tugaydi)
```

- **FOYDALANILGAN ADABIYOTLAR bo'limi YO'Q** (rahbar talabi, 2026-11-26) — 5-bo'limga qara.
- **MUNDARIJA YO'Q** (rahbar talabi, 2026-12-02: "mundarija kerak emas"): `\tableofcontents` ishlatilmaydi.
- **Alohida KIRISH YO'Q** (rahbar talabi, 2026-12-02): kirish mazmuni — mavzuning ahamiyati, 2–3 xatboshi —
  "I BOB. ... NAZARIYASI" sarlavhasi ostida, 1.1 dan oldin yoziladi. "Mustaqil ishning maqsadi",
  "vazifalari" ro'yxati va "Ish ikki bobdan iborat..." kabi reja gaplari YOZILMAYDI.
- Har bir bob (I BOB, II BOB, XULOSA) yangi betdan; sarlavha qalin, bosh harflarda
  (`\large`, ~14 pt). Bo'lim sarlavhasi `1.1. Nomi` — qalin, 12–14 pt, chapda. Bob ichida bo'limlar
  orasiga `\newpage` qo'yilmaydi (bet yarim bo'sh qoladi).
- **I BOB:** 3 ta bo'lim; ta'riflar, keltirib chiqarishlar, raqamlangan formulalar, kerak bo'lsa jadval
  va rasm (masalan, asosiy oqimlar jadvali, superpozitsiya rasmi). Matnda `[1, 3]` kabi havolalar YO'Q.
- **2.1:** kichik kirish (1–2 jumla: har bir masala sharti sxemada ko'rsatilgan), keyin har bir masala
  **shu tartibda** (rahbar talabi, 2026-12-02):
  - `**N-masala.**` + shart (qo'llanmadagi shartni o'z so'zi bilan, ma'nosini o'zgartirmay);
  - **shart sxemasi** — darhol shartdan keyin (4-bo'lim), raqamsiz va nomsiz;
  - `*Yechish.*` — bosqichma-bosqich, I bobdagi formulalarga `(2) dan` kabi havola bilan;
  - `**Javob:**` — yakuniy natija, birliklari bilan.
  Sarlavha + shart + sxema bitta betda turadi (`samepage`), shart bet chegarasida bo'linmaydi.
  - Qo'llanma javobi bilan farq chiqsa — `*Izoh.*` bilan sababi (namunadagi 9-masala kabi).
- **2.2:** jadval `№ | Javob | Qo’llanma bilan` — 15 qator, oxirgi ustunda "mos" yoki farq izohi.
  Qo'llanmada javoblar jadvali bo'lsa (to'plam oxirida), solishtirish shu bilan qilinadi.
- **XULOSA:** 1 xatboshi + raqamlangan 5–7 band (nazariy natijalar + masalalar bo'yicha natija).

## 4. Formulalar, rasmlar, jadvallar

- Alohida formulalar `equation` (raqam o'ng chetda), **butun ish bo'yicha ketma-ket (1), (2), ...**;
  havola `(\ref{...})` — matnda "(2) dan", "(3) ga ko’ra". Masala yechimidagi oraliq formulalar raqamsiz
  (`\[ ... \]` yoki matn ichida). Hisoblashlar matn ichida `$...$`.
- Jadval nomi jadval **ustida**: `Jadval N. Nomi`.
- **Masala rasmi = masala SHARTI sxemasi, YECHIMI EMAS** (rahbar talabi, 2026-12-02; 2026-11-25 dagi
  "hisoblangan grafiklar" qoidasi BEKOR). Namuna: qabul qilingan "Gidrostatik bosim" mustaqil ishi.
  - Masalada tasvirlangan qurilma/vaziyat chiziladi (idish, quvur, Venturi, manometr, Pito naychasi,
    sifon, nasos, mo'ri, bino va h.k.) — shu masalaga xos, boshqa masalaniki bilan bir xil andoza emas;
  - sxemada shartdagi **berilgan kattaliklar** son qiymati bilan (oq ramkali yorliq) va **topilishi kerak
    bo'lganlar** `?` bilan (`v = ?`, `Q = ?`); o'lchamlar ikki uchli strelka bilan; atmosfera bosimi qizil
    strelkalar, oqim yo'nalishi ko'k strelka; taqqoslash tekisligi `0–0`;
  - yechim natijasi, grafik, o'q-shkala va legenda YO'Q; javob sonlari sxemaga yozilmaydi;
  - rasm tepasida — ramka ichida qisqa sarlavha (masala nomi), rasm raqami va `\caption` YO'Q;
    matnda "N-rasmda ..." havolalar YO'Q;
  - matplotlib, 300 dpi, och bej yumaloq ramka, shrift CMU Serif + `mathtext.fontset=cm`, yozuvlar o'zbekcha,
    o'nli vergul; eni matn enining ~60%; yorliqlar ustma-ust tushmasin, ramkadan chiqmasin (har PNG ko'riladi);
  - LaTeX'da suzmaydigan makro: shartdan keyin `\shartrasm{mNN}` (shablonda bor). AI rasm ishlatilmaydi.
- I bobdagi nazariy rasm (bo'lsa) — oddiy `figure`, ostida `Rasm N. Nomi` (`\figurename{Rasm}`).
- Shart bloki sig'masa keyingi betga o'tadi va bet oxirida bo'sh joy qolishi mumkin — bu qabul qilinadi
  (tartib talabi), lekin bet yarmidan ko'p bo'sh qolsa, rasm enini kichraytirib tekshiriladi.

## 5. Adabiyotlar

- **Ishda adabiyotlar ro'yxati YOZILMAYDI va matnda `[1, 2]` havolalar QO'YILMAYDI** (rahbar talabi,
  2026-11-26). `thebibliography`, `\cite` ishlatilmaydi; ish XULOSA bilan tugaydi.
- Adabiyotlar baribir **mazmun manbai** sifatida o'qiladi: amaliy to'plam (`3_mex`) va Xudoynazarov darsligi
  albatta; qo'shimcha klassik darsliklar — faqat haqiqiyligi tekshirilganlari (umumiy yoriqnoma, 11-bo'lim).
- Qaysi ta'rif/formula/masala qaysi kitobdan (kitob, §, bet) — `manba/manbalar.md` da yoziladi (ichki hisob,
  rahbar so'rasa javob berish uchun). Matnda "o'quv qo'llanmadagi 15 ta masala" kabi havolasiz eslatish mumkin.

## 6. Texnik qoidalar

- Kompilyator: **XeLaTeX** (MiKTeX, foydalanuvchi kompyuterida); har kompilyatsiya 2 marta.
- Shrift: `\setmainfont{CMU Serif}`. Kirill harflar ham CMU Serif'da bor.
- Agar `unicode-math` kerak bo'lsa: `\setmathfont{latinmodern-math.otf}` (nomi bilan topilmaydi);
  lekin namunadagidek klassik CM formulalar uchun `unicode-math` shart emas.
- `latexmk` ishlatilmaydi (Perl yo'q).
- Codex sandbox'ida tarmoq yo'q — MiKTeX yangi paketni yuklay olmaydi. Faqat shablondagi paketlar
  ishlatiladi; shablon oldindan (sandbox'dan tashqarida) kompilyatsiya qilinib paketlar o'rnatilgan.
- Overleaf'da ham kompilyatsiya bo'lishi kerak: standart paketlar, nisbiy yo'llar, bo'limlar `\input` bilan.
  (Overleaf'da CMU Serif `cm-unicode` paketi bilan mavjud.)

## 7. Sifat tekshiruvi (har bir tayyor PDF uchun)

1. Kompilyatsiya logida xato (`!`) yo'q; `undefined references`, `Missing character`, `Overfull \hbox`
   (> 5pt) yo'q yoki hisobotda izohlangan.
2. Har bir bet rasm qilib ko'rib chiqiladi: matn chetdan chiqmagan, bo'sh/yarim bo'sh bet yo'q
   (bob oxiridan tashqari), sarlavha bet oxirida yolg'iz qolmagan, shart sxemadan ajralmagan, formulalar to'g'ri.
3. Bet soni 16–20; 15 masalaning hammasi yechilgan, har birida shart → sxema → yechim → javob; 2.2-jadvalda 15 qator.
4. Har bir masala javobi Python bilan tekshirilgan va qo'llanma javobi (bo'lsa) bilan solishtirilgan.
5. Muqova ma'lumotlari `malumot.md` bilan bir xil.
6. Mundarija, alohida KIRISH, maqsad/vazifalar gaplari, adabiyotlar ro'yxati va `[N]` havolalar yo'q;
   muqovada Bajardi bloki fan nomidan oldin; masala rasmlari shart sxemalari (yechim grafigi emas);
   o'nli kasrlar vergul bilan (matnda ham, rasmlarda ham).
7. `manba/tex/` alohida papkada mustaqil kompilyatsiya bo'ladi (Overleaf zip uchun).
