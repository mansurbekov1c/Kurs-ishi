# Sifat tekshiruvi (har bir tayyor fayl uchun)

1. .docx ni LibreOffice bilan PDF'ga aylantir va bet sonini tekshir (~25 bet).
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
   (istisno: muqova, mundarija, oxirgi bet). PDF'da har bir bet oxirgi qatorining o'rni o'lchanadi.
8. Formulalar Professional ko'rinishda (kasr, indeks, daraja haqiqiy), raqamlari o'ng chetda,
   ketma-ket va takrorlanmagan.
9. Rasmlar soni 3–5 ta, nomlari `N.M-rasm. Nomi` tuzilishida, rasm ostida.
10. Adabiyotlar haqiqiy: berilgan va internetdan topilgan manbalar aralash, internetdan olinganlari
    tekshirilgan va `malumot.md` da havolasi bor; har biri matnda ishlatilgan.

## Word'da tekshirish

Yakuniy tekshiruvni va PDF'ni foydalanuvchi o'zi Word'da qiladi. Claude faqat .docx ni yig'adi va
LibreOffice bilan yuqoridagi tekshiruvni bajaradi — kompyuterda Word'ni ochib tekshirmaydi.
Sinov (birinchi talaba ishi, 2026-10-01): LibreOffice PDF Word PDF bilan bir xil emas — shriftlar
almashadi (Liberation Serif, OpenSymbol), formulalar kichikroq, qator va bet bo'linishlari farq
qiladi. Shuning uchun yakuniy PDF'ni foydalanuvchi Word'da ("Save As → PDF") yasaydi; LibreOffice
PDF faqat ichki tekshiruv uchun (`manba/tekshiruv/`).
