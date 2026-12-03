# Kurs ishi — to'liq qoidalar ("katta xotira")

Bu repo talabalar uchun kurs ishi tayyorlashning umumiy qoidalari, shabloni va Word yig'uvchi
dasturini saqlaydi. Ish papkasi — bitta yuqoridagi `kurs_ishi/` (u yerdagi kichik `CLAUDE.md` ga qara).

**Muhim:** bu repoga talaba ismlari, matnlari, tayyor fayllar va adabiyotlar yozilmaydi.
Repo OCHIQ (public). Qoida yozganda ham ism-familiya ishlatilmaydi: namuna fayl nomi o'rniga uning mavzusi
("Gidrostatik bosim" namunasi), sinov talabasi o'rniga "birinchi talaba ishi", rahbar o'rniga "rahbar";
kompyuter yo'llari `C:\Users\<ism>` emas, `%LOCALAPPDATA%` / `$env:APPDATA` ko'rinishida.

## Umumiy talablar

- Hajmi: muqova bilan **25–28 bet**, har bir bet oxirigacha to'ldiriladi.
- Har bir kurs ishida **3–5 ta rasm** (chizma, diagramma, sxema, grafik).
- Mavzuga doir **formulalar** — Professional ko'rinishda, ketma-ket raqamlangan.
- Tafsilotlar quyidagi fayllarda:

| Fayl | Mazmuni |
|---|---|
| `qoidalar/yoriqnoma.md` | **asosiy yo'riqnoma**: muqova, tuzilma, formatlash, formulalar, rasmlar, adabiyotlar |
| `qoidalar/sifat-tekshiruvi.md` | topshirishdan oldingi tekshiruv |
| `shablon/logo.png` | universitet logosi (muqova uchun) |
| `ish-tartibi/` | repodan tashqaridagi qoida fayllarining nusxalari (ism-familiyalarsiz, 2026-12-03) |
| `GEMINI.md` | Gemini (fayllarga kira olmaydigan AI) uchun o'qish tartibi va ish usuli |
| `latex/` | **LaTeX ishlari** (alohida bo'lim, natija PDF): `latex/README.md` dan boshlanadi |

**`ish-tartibi/` sinxroni:** `kurs_ishi/AGENTS.md`, `kurs_ishi/CLAUDE.md`, `talaba-anketa.md`, `topshiriq-andoza.md`,
`materiallar/adabiyotlar-royxati.md` yoki `latex/materiallar/adabiyotlar-royxati.md` o'zgarsa — `ish-tartibi/` dagi
nusxasini ham yangila (talaba ismlarisiz) va commit qil. Gemini faqat repodagi nusxani ko'radi.

## Ish usuli

- Matn `talabalar/N.Familiya_Ism/manba/matn/` da bo'limlarga bo'lib yoziladi; .docx har doim shu manbadan
  `dastur/` orqali qayta yig'iladi. Tayyor .docx qo'lda tahrirlanmaydi.
- Formulalar Word'ning o'z formulasi (OMML) sifatida qo'yiladi, rasm sifatida emas.
- Chizmalar kod orqali chiziladi; manba kodi talaba papkasidagi `manba/chizmalar/` da saqlanadi.
- Har bir tayyor fayl `qoidalar/sifat-tekshiruvi.md` bo'yicha tekshiriladi.

## Qoidalarni yangilash

Foydalanuvchi yangi qoida aytsa yoki biror narsani tuzatsa, tegishli `qoidalar/*.md` faylga yoz
va commit qil. Commit xabari qisqa, o'zbek tilida.
