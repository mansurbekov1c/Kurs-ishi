# Sifat tekshiruvi (har bir tayyor fayl uchun)

1. Bet soni (25–28) va so'z soni (5000–5400) **Word'da** o'lchanadi: `Kurs-ishi/word/dastur/word_olchov.ps1`.
   LibreOffice PDF (`manba/tekshiruv/`) faqat formula, rasm va jadvallarni ko'rish uchun.
2. Har bir betni rasm qilib ko'rib chiq:
   - matn siljimagan, bo'sh betlar yo'q;
   - sarlavhalar betning oxirida yolg'iz qolmagan;
   - jadvallar va chizmalar sinmagan, ostidagi nomi va raqami bor;
   - formulalar to'g'ri ko'rinadi va raqamlangan.
3. Reja: sarlavha REJA, bandlar bob/bo'lim nomlariga mos, bet raqamlari va nuqtalar yo'q.
4. Formatlash `yoriqnoma.md` ga mos (hoshiya, shrift, interval, sahifa raqami).
5. Titul varag'idagi ma'lumotlar `malumot.md` bilan bir xil.
6. Matndagi har bir chizma, formula va adabiyotga havola mavjud raqamga ishora qiladi.
7. Har bir betning oxiri to'lgan: bob oxirlari va rasmlar atrofida bo'sh joy qolmagan
   (istisno: muqova, mundarija, oxirgi bet). Word'da `word_olchov.ps1` bilan o'lchanadi (y < 735 = to'lmagan).
   Sabab odatda sig'magan rasm: rasm kichraytiriladi yoki matnning boshqa joyiga ko'chiriladi.
8. Formulalar Professional ko'rinishda (kasr, indeks, daraja haqiqiy), raqamlari o'ng chetda,
   ketma-ket va takrorlanmagan.
9. Rasmlar soni 3–5 ta, nomlari `N.M-rasm. Nomi` tuzilishida, rasm ostida.
10. Adabiyotlar haqiqiy: berilgan va internetdan topilgan manbalar aralash, internetdan olinganlari
    tekshirilgan va `malumot.md` da havolasi bor; har biri matnda ishlatilgan.
11. Dastur kodi bo'lsa — ramkali kulrang listing (dastur o'zi chizadi), faqat asosiy funksiyalar,
    ishga tushirish qismi (`__main__`) va ortiqcha bo'sh qatorlar yo'q; kod matnda izohlangan.

## Word'da tekshirish

Bet soni, bet to'lishi va so'z soni Word'da o'lchanadi (`word_olchov.ps1`: faylni faqat o'qish uchun
ochadi va saqlamay yopadi; Word ochiq, hujjat yopiq bo'lishi kerak). Sinov (2026-12-11): LibreOffice 28 bet,
Word 31 bet ko'rsatgan, rasmlar sig'may Word'da 2 ta bet to'lmay qolgan — foydalanuvchi topgan.
LibreOffice'da ba'zi matritsa/sistema formulalari o'ng chetda kesilgandek ko'rinadi, Word'da esa to'liq —
bu xato emas. Yakuniy ko'rik va PDF (F12) — foydalanuvchida.
Sinov (birinchi talaba ishi, 2026-10-01): LibreOffice PDF Word PDF bilan bir xil emas — shriftlar
almashadi (Liberation Serif, OpenSymbol), formulalar kichikroq, qator va bet bo'linishlari farq
qiladi. Shuning uchun yakuniy PDF'ni foydalanuvchi Word'da ("Save As → PDF") yasaydi; LibreOffice
PDF faqat ichki tekshiruv uchun (`manba/tekshiruv/`).
