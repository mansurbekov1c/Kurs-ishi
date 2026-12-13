> **Nusxa.** Asli kompyuterda: `kurs_ishi/word/AGENTS.md` (Word kurs ishini yozish tartibi). Repoga 2026-12-03 da qo'shilgan, tuzilma 2026-12-11 da yangilangan;
> talaba ismlari olib tashlangan. Ichidagi yo'llar `kurs_ishi/` papkasiga nisbatan yozilgan: `Kurs-ishi/...` = shu repo.

# Word kurs ishi — Codex uchun ko'rsatma (word/AGENTS.md)

> Vazifa `latex/` papkasidagi talaba uchun bo'lsa — bu fayl EMAS, `Kurs-ishi/latex/codex.md` amal qiladi.
> Barcha yo'llar `kurs_ishi/` ga nisbatan (Codex shu papkada ishga tushiriladi). `<fan>` — fan papkasi,
> masalan `analitik-mexanika`, `sonli-usullar`.

Sen bu papkada (`kurs_ishi/`) talaba uchun kurs ishini yozasan va tayyor Word (.docx) fayl yasaysan.
Vazifa `word/<fan>/talabalar/N.Familiya_Ism/topshiriq.md` faylida beriladi. Papkani, anketani, adabiyotlar
tanlovini va topshiriqni Claude tayyorlaydi; matn, chizmalar va .docx ni SEN tayyorlaysan.
Ish davomida foydalanuvchidan savol so'rama (u yonida bo'lmasligi mumkin): eng oqilona qarorni o'zing
qabul qil va nima qilganingni `manba/hisobot.md` ga yoz.

## 1. Boshlashdan oldin o'qi (hech narsa yozishdan oldin, to'liq)

1. `Kurs-ishi/word/yoriqnoma.md` — ASOSIY qoidalar (muqova, tuzilma, formatlash, formulalar, rasmlar, adabiyotlar).
2. `Kurs-ishi/word/sifat-tekshiruvi.md` — topshirishdan oldingi tekshiruv.
3. `Kurs-ishi/word/dastur/README.md` — Word yig'uvchi dastur va matn belgilash jadvali.
4. `word/<fan>/fan.md` — shu fanning kitoblari ro'yxati, mazmuni, adabiyotlar ro'yxatiga yoziladigan tayyor satrlar.
5. `word/<fan>/talabalar/N.Familiya_Ism/topshiriq.md` va `manba/malumot.md` — shu talabaning vazifasi.

Kitoblar `word/<fan>/adabiyotlar/` da (qaysilari kerakligi `topshiriq.md` da), shakl namunasi `word/namuna/` da.
`topshiriq.md` yoriqnomaga zid bo'lsa — `topshiriq.md` ustun (u aniq shu talaba uchun).

## 2. Muhitni tekshir (birinchi qadam)

Kerak: Python (`python`, `python3` yoki `py`), python-docx, lxml, pdfplumber, matplotlib, pandoc, LibreOffice (`soffice`).
Bular kompyuterga (tizimga) bir marta o'rnatilgan bo'lishi kerak — foydalanuvchi o'rnatadi.
Biror narsa yetishmasa: **o'zing yuklab o'rnatma** (Python, pandoc, LibreOffice, 7zip, pip paketlari —
hech biri talaba papkasiga ham, `kurs_ishi/` ning boshqa joyiga ham yuklanmaydi). Ishni to'xtat va
`manba/hisobot.md` ga nima yetishmasligini va uni o'rnatish buyrug'ini yoz.
Sabab: 2026-11-12 da Codex talaba papkasiga `manba/muhit/` (2,3 GB: Python, LibreOffice, pandoc) o'rnatgan;
talaba papkasida faqat 3-bo'limdagi fayllar turadi.
Formulani rasm yoki oddiy matn qilib, yoki dasturni aylanib o'tib "taxminiy" .docx yasama — qoidalar
buzilgan fayl "tayyor" hisoblanmaydi.

## 3. Fayllar qayerga yoziladi (qat'iy)

- Faqat shu talabaning papkasi `word/<fan>/talabalar/N.Familiya_Ism/` ichiga yoz:
  - `manba/matn/` — matn bo'limlari (`01_kirish.md`, `02_1_....md`, `02_2_....md`, `02_3_....md`, reja 4 bo'limli bo'lsa `02_4_....md`, `03_xulosa.md`, `04_adabiyotlar.md`);
  - `manba/chizmalar/` — rasmlar (.png) va ularni chizadigan kod (.py);
  - `manba/hisob/` — mavzuda raqamli hisob bo'lsa, hisoblash kodi va natijalari;
  - `manba/manbalar.md` — qaysi ta'rif/formula/masala qaysi kitobdan (kitob, §/bo'lim, bet) va internet manbalari havolasi bilan;
  - `manba/hisobot.md` — oxirida qisqa hisobot (3-bo'lim "Hisobot" ga qara);
  - tayyor `Familiya_Ism.docx` — talaba papkasining yuqori qismida.
- Bu ro'yxatdan boshqa papka/fayl yaratma (o'rnatish fayllari, kesh, `muhit/`, `tmp/` va h.k.).
  Vaqtinchalik fayl kerak bo'lsa — `manba/tekshiruv/` ichida, ish oxirida o'chir.
- `Kurs-ishi/` (git repo) ni FAQAT O'QI. Unga hech narsa yozma, git commit/push qilma.
- `word/<fan>/adabiyotlar/`, `word/<fan>/fan.md` va `word/namuna/` ni FAQAT O'QI (kitoblarni o'zgartirma, ko'chirma, o'chirma).
- Boshqa talabalar papkalariga tegma.
- Tayyor .docx ni qo'lda tahrirlama: o'zgarish faqat `manba/` orqali, keyin qayta yig'iladi.

## 4. Ish tartibi

1. **Adabiyotni o'qi.** `topshiriq.md` da ko'rsatilgan kitoblarning mavzuga tegishli boblarini o'qi
   (`pdftotext -layout` yoki pdfplumber). Eslatma: kirill kitoblarda OCR matni buzilgan bo'lishi mumkin
   (ayniqsa formulalar) — formulani kitobdan ko'chirishdan oldin mantiqan va Python bilan tekshir.
   Kitobdan olingan har bir fikrni o'z so'zing bilan, ilmiy uslubda yoz; jumlalarni so'zma-so'z ko'chirma.
2. **Internet.** Tarmoqqa ruxsat bo'lsa, mavzuga mos qo'shimcha manbalarni qidir (`yoriqnoma.md`, 11-bo'lim)
   va ularning haqiqatan mavjudligini sahifasida tekshir (muallif, nom, nashriyot/jurnal, yil, havola).
   Tarmoq yo'q bo'lsa — faqat berilgan kitoblardan foydalan. Hech qachon manbani, muallifni, yilni,
   sahifa raqamini yoki sitatani TO'QIMA. Aniq bilmasang — yozma. 8–10 manba talabini haqiqiy manba bilan
   bajara olmasang, kamroq yoz va hisobotda ochiq ayt.
3. **Matn.** Hajm: butun ish 5000–5400 so'z (Word sanog'i), muqova bilan 25–28 bet (Word'da):
   kirish ~800, har bir bo'lim ~1400–1500, xulosa ~450 so'z. Tuzilma: `yoriqnoma.md` 5–7, 10-bo'lim.
   Har bir bo'limda 3–6 ta raqamlangan formula (hosil qilish bosqichlari bilan) va kamida 2 ta yechilgan
   masala: **Masala.** / **Berilgan:** / **Topish kerak:** / **Yechish:** / **Javob:** (har yorliq alohida xatboshi).
   Masalalardagi barcha raqamli natijalarni Python bilan hisoblab tekshir. Xulosa kamida 7 band.
   Til: o'zbek (lotin), ilmiy uslub; atamalar butun ishda bir xil; ruscha so'zlar yo'q;
   kirill kitoblardagi atamalarni o'zbek lotiniga o'gir.
4. **Belgilash.** Matn `Kurs-ishi/word/dastur/README.md` dagi belgilash bo'yicha yoziladi. Muhimlari:
   bitta xatboshi = bitta qator; bob `# I. Kirish`, bo'lim `## 2.1. Nomi`; matn ichidagi har bir
   matematik belgi `$...$` (LaTeX); alohida formula bitta qatorda `$$ ... $$ {#nom}`, havola `@eq:nom`;
   rasm `!rasm nom | fayl.png | eni_sm | Rasm nomi`, havola `@rasm:nom-rasm`; raqamni (formula, rasm)
   dastur o'zi qo'yadi — sen yozma; adabiyot qatorlari `| ` bilan boshlanadi.
   `II. Asosiy qism` sarlavhasi `02_1_...md` ning birinchi qatorida bo'ladi. Masala yechimidagi oraliq
   hisoblar raqamsiz: `$$ ... $$ {-}`. Jadval `!jadval nom | Nomi` + `|| a | b |` qatorlar (havola `@jadval:nom`),
   dastur kodi ```` ``` ```` ichida (faqat asosiy funksiyalar, `__main__` qismisiz).
5. **Chizmalar.** 3–5 ta (odatda 4) rasm, matplotlib bilan, 300 dpi, oq fon, rasm ichida sarlavha YO'Q,
   yozuvlar o'zbekcha lotin, shrift ≥ 12, `usetex` yo'q. Har biri matnda bir marta havola qilinib izohlanadi.
   Rasm kodi `manba/chizmalar/` da qoladi.
6. **Yig'.** `kurs_ishi/` papkasidan: `python Kurs-ishi/word/dastur/yigish.py word/<fan>/talabalar/N.Familiya_Ism`
   (to'liq rejim). Dastur har bir bet oxiridagi bo'sh joyni chiqaradi; "to'lmagan" betlar uchun matnni
   (jumla qo'shish/qisqartirish, rasm o'rnini almashtirish) `manba/matn/` da tuzatib qayta yig' (5 martagacha).
   Bu o'lchov LibreOffice'niki — yakuniy o'lchov Word'da: `powershell -ExecutionPolicy Bypass -File
   Kurs-ishi/word/dastur/word_olchov.ps1 "<to'liq yo'l>\Familiya_Ism.docx"` (Word o'rnatilgan bo'lsa; `--tez`
   bilan yig'ib, Word'da to'lmagan betlarni tuzat). Word bo'lmasa — hisobotda "Word'da o'lchanmadi" deb yoz.
7. **Tekshir.** `sifat-tekshiruvi.md` bo'yicha. Qo'shimcha: har bir `@eq:` va `@rasm:` mavjud nomga ishora
   qilsin; adabiyotlardagi har bir manba matnda ishlatilgan bo'lsin; bet soni 25–28; formulalar haqiqiy
   Word formulasi (OMML); 3–5 rasm, nomlari ostida.
8. **Hisobot.** `manba/hisobot.md`: nima tayyorlandi; so'z va bet soni; qaysi tekshiruvlar o'tdi/o'tmadi;
   ishlatilgan har bir internet manbasining havolasi; muammolar va bajarilmagan ishlar — ochiq, yashirmasdan.

## 5. Eslatmalar

- LibreOffice formulalarni 12 pt da chizadi, Word esa 14 pt da; Word'da bet soni 3 betgacha ko'p chiqishi mumkin
  (2026-12-11 sinovi) — shuning uchun bet o'lchovi `word_olchov.ps1` bilan. Yakuniy ko'rik va PDF'ni foydalanuvchi qiladi. Formulalarni MathType'ga ham u o'zi o'tkazadi
  (kerak bo'lsa). Formulalar uslubi — `Kurs-ishi/word/yoriqnoma.md` 8-bo'lim (2026-12-11 dan STIX + jadval; `--eski` — eski uslub).
- Talabaning ismi, matni va fayllari hech qachon GitHub repo (`Kurs-ishi/`) ga tushmasligi kerak.
- Tuzatish vazifasida (`tuzatish.md`): avval `manba/malumot.md` va `manba/matn/` ni o'qi, faqat so'ralgan joyni
  o'zgartir, qayta yig', o'zgarishni `malumot.md` dagi tarixga sana bilan yoz.
