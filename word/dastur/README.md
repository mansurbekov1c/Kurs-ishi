# Dastur — Word (.docx) yig'uvchi

`yigish.py` talaba papkasidagi manba matn va chizmalardan tayyor `.docx` ni yig'adi.

```
python3 Kurs-ishi/word/dastur/yigish.py word/<fan>/talabalar/N.Familiya_Ism          # to'liq: docx + PDF tekshiruvi
python3 Kurs-ishi/word/dastur/yigish.py word/<fan>/talabalar/N.Familiya_Ism --tez    # faqat docx
```

### Formulalar uslubi (2026-12-11 dan yangi uslub odatiy)

| | Yangi uslub (odatiy) | Eski uslub: `--eski` |
|---|---|---|
| Shrift | STIX Two Math (Times'ga o'xshash) | Cambria Math |
| Alohida formula | chegarasiz 1×3 jadval: o'rtada displey formula, o'ngda `(n)` oddiy matn | markaziy va o'ng tab, formula matn ichidagi kichik ko'rinishda |
| Kasr, yig'indi chegaralari | to'liq o'lchamda, chegaralar ustida/ostida | kichraygan, chegaralar yonida |

- **Muammo chiqsa** (domla qabul qilmasa) — darhol eski uslub: buyruqqa `--eski` qo'shiladi; doimiy qaytish uchun
  `yigish.py` dagi `MATEMATIK_SHRIFT = ESKI_SHRIFT`, `DISPLEY = False` va `yoriqnoma.md` 8-bo'lim qaytariladi.
- STIX Two Math kompyuterda o'rnatilgan bo'lishi kerak: `kurs_ishi/word/shrift/shrift-ornatish.ps1` (shrift OFL
  litsenziyali, MiKTeX `stix2-otf` paketidan). O'rnatilmagan bo'lsa `yigish.py` ogohlantiradi.
- `--matshrift="..."` — formulalar shriftini istalganiga almashtirish.

Nega jadval: raqam formulaning ichida bo'lsa (Word'ning `formula#(n)` usuli), MathType "Convert Equations" uni
formulaga qo'shib o'girishi mumkin. Jadvalda raqam formuladan tashqarida — MathType faqat formulani o'giradi
(shrift muhim emas: MathType o'z uslubini qo'yadi), `mathtype_olcham.py` ham jadval ichidagi formulalarni kattalashtiradi.


Kerak: python-docx, lxml, pdfplumber, pandoc (formulalar uchun), LibreOffice (`soffice`, PDF tekshiruvi uchun).

Nima qiladi:
- `manba/malumot.md` dagi anketa jadvalidan muqovani to'ldiradi (yozilmagan maydonlar — standart qiymatlar);
- `manba/matn/*.md` fayllarini nom tartibida o'qiydi;
- formulalarni pandoc orqali Word formulasiga (OMML, STIX Two Math yoki `--eski` da Cambria Math, 14 pt) aylantiradi, keshni
  `manba/tekshiruv/formulalar_kesh.json` da saqlaydi;
- LibreOffice bilan PDF qilib, mundarija sahifa raqamlarini va muqova pastki bo'shlig'ini avtomatik
  moslaydi (`manba/tekshiruv/mundarija.json`), har bir bet oxiridagi bo'sh joyni chiqaradi
  (>30 pt — bet to'lmagan).

## Matn belgilash (`manba/matn/*.md`)

| Yozuv | Natija |
|---|---|
| `# I. Kirish` | bob sarlavhasi (yangi betdan, bosh harflarda, markazda) |
| `## 2.1. Nomi` | bo'lim sarlavhasi (qalin, markazda) |
| oddiy qator | xatboshi (1,25 sm chekinish bilan); bitta xatboshi = bitta qator |
| `\| matn` | chekinishsiz xatboshi (adabiyotlar ro'yxati uchun) |
| `$...$` | matn ichidagi formula (LaTeX) |
| `$$ ... $$ {#nom}` | alohida qatordagi formula: markazda, raqami o'ng chetda; `{#nom}` ixtiyoriy |
| `$$ ... $$ {-}` | raqamsiz alohida formula (masala yechimidagi oraliq hisoblar uchun) |
| `@eq:nom` | formula raqamiga havola, masalan `(@eq:nom) formuladan` |
| `!rasm nom \| fayl.png \| eni_sm \| Rasm nomi` | rasm (`manba/chizmalar/` dan) va ostida `N.M-rasm. Nomi` |
| `@rasm:nom` | rasm raqami, masalan `(@rasm:nom-rasm)` |
| `!jadval nom \| Jadval nomi` va keyingi `\|\| a \| b \| c \|` qatorlar | jadval: ustida `N.M-jadval. Nomi` (12 pt), birinchi qator — sarlavha; kataklarda `$...$` mumkin (`\|` belgisi ishlatilmaydi) |
| `@jadval:nom` | jadval raqami, masalan `(@jadval:nom-jadval)` |
| `**qalin**`, `*kursiv*` | shrift |
| `% izoh` | e'tiborga olinmaydi |
| ```` ``` ```` … ```` ``` ```` | dastur kodi listingi: ingichka ramkali och kulrang blok, Courier New 10 pt, qator oralig'i 11,5 pt; chekinishlar va tutuq belgilari o'zgarmaydi, ketma-ket bo'sh qatorlar bittaga qisqaradi |

Tutuq belgilari avtomatik bir xil qilinadi: `o'`, `g'` → `o‘`, `g‘`; qolgan `'` → `’`; `"..."` → `“...”`.

## Eslatma: LibreOffice va Word farqi

LibreOffice formulalarni 12 pt da chizadi, Word esa 14 pt da. Shuning uchun formulali
betlarda PDF hisobotidagi bo'sh joy Word'dagidan biroz farq qilishi mumkin (sinovda farq bob oxirida
~120 pt, rasmlar esa bir xil betlarga tushdi). Yakuniy tekshiruvni foydalanuvchi o'zi Word'da qiladi.

## Word'dagi bet joylashuvini tekshirish (`word_olchov.ps1`)

LibreOffice PDF bet sonini Word'dan kam ko'rsatishi mumkin (sinov 2026-12-11: LibreOffice 28, Word 31 bet).
Shuning uchun bet to'lishi va bet soni Word'da o'lchanadi: Word ochiq, hujjat yopiq holda
`powershell -ExecutionPolicy Bypass -File word_olchov.ps1 "<yo'l>\Familiya_Ism.docx"`. Skript faylni faqat o'qish uchun
ochadi, har bet oxirining o'rnini chiqaradi va saqlamasdan yopadi. To'lmagan bet sababi odatda sig'magan rasm/jadval:
rasmni matnning keyinroq joyiga ko'chirish yoki o'lchamini o'zgartirish bilan tuzatiladi.
