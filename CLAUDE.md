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
| `word/yoriqnoma.md` | **Word kurs ishi — asosiy yo'riqnoma**: muqova, tuzilma, formatlash, formulalar, rasmlar, adabiyotlar (11, 12-bo'limlar LaTeX uchun ham umumiy) |
| `word/sifat-tekshiruvi.md` | topshirishdan oldingi tekshiruv |
| `word/dastur/` | `.docx` yig'uvchi dastur (`yigish.py`) va matn belgilash qo'llanmasi |
| `word/shablon/logo.png` | universitet logosi (muqova uchun) |
| `ish-tartibi/` | repodan tashqaridagi qoida fayllarining nusxalari (ism-familiyalarsiz; tuzilma 2026-12-11) |
| `GEMINI.md` | Gemini (fayllarga kira olmaydigan AI) uchun o'qish tartibi va ish usuli |
| `latex/` | **LaTeX ishlari** (alohida bo'lim, natija PDF): `latex/README.md` dan boshlanadi |

**Repo tuzilmasi:** ish papkasi kabi tur bo'yicha — `word/` (Word kurs ishi) va `latex/` (LaTeX mustaqil ishi).

**Ish papkasi tuzilmasi (2026-12-11 dan):** `kurs_ishi/word/<fan>/` va `kurs_ishi/latex/<fan>/` — avval ish turi, ichida fan;
har bir fan papkasida `fan.md` (fan pasporti + kitoblar ro'yxati), `adabiyotlar/`, `namuna/`, `talabalar/N.Familiya_Ism/`
(raqamlash har fanda 1 dan). Batafsil: `ish-tartibi/ish-papkasi.md`.

**`ish-tartibi/` sinxroni** (asl fayl → nusxa):

| Asl fayl (`kurs_ishi/` da) | Nusxa |
|---|---|
| `CLAUDE.md` | `ish-tartibi/ish-papkasi.md` |
| `word/AGENTS.md` | `ish-tartibi/word-yozish-tartibi.md` |
| `talaba-anketa.md` | `ish-tartibi/talaba-anketa.md` |
| `word/topshiriq-andoza.md` | `ish-tartibi/topshiriq-andoza.md` |
| `word/<fan>/fan.md`, `latex/<fan>/fan.md` | `ish-tartibi/fan-<fan>.md` |

Asl fayl o'zgarsa yoki yangi fan qo'shilsa — nusxasini ham yangila (talaba ismlarisiz) va commit qil.
Gemini faqat repodagi nusxani ko'radi.

## Ish usuli

- Matn `word/<fan>/talabalar/N.Familiya_Ism/manba/matn/` da bo'limlarga bo'lib yoziladi; .docx har doim shu manbadan
  `word/dastur/` orqali qayta yig'iladi. Tayyor .docx qo'lda tahrirlanmaydi.
- Formulalar Word'ning o'z formulasi (OMML) sifatida qo'yiladi, rasm sifatida emas.
- Chizmalar kod orqali chiziladi; manba kodi talaba papkasidagi `manba/chizmalar/` da saqlanadi.
- Har bir tayyor fayl `word/sifat-tekshiruvi.md` bo'yicha tekshiriladi.

## Qoidalarni yangilash

Foydalanuvchi yangi qoida aytsa yoki biror narsani tuzatsa, tegishli qoida fayliga (`word/*.md` yoki `latex/*.md`) yoz
va commit qil. Commit xabari qisqa, o'zbek tilida.
