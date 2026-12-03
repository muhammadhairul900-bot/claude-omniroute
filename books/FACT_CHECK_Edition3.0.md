# Laporan Semakan Fakta: Flowers Coloring Book Vol. 1, Edition 3.0

**Tarikh:** 3 Disember 2026
**Fail:** `books/Flowers_Coloring_Book_Vol1_Edition3.0_FINAL.pdf`
**Kaedah:** Skill `fact-checker`. Graf `graphify` digunakan untuk mencari lokasi fakta dalam buku. Sumber rujukan ialah NParks Flora & Fauna Web dan sumber yang disenaraikan di halaman 49 buku.

## Ringkasan

| | Bilangan |
|---|---|
| Item yang disemak | 123 |
| ✅ Tepat | 116 |
| ❌ / ⚠️ Dibetulkan | 7 isu (52 suntingan teks) |

Item yang disemak:

| Kategori | Item |
|---|---|
| Nama bunga (Melayu, Inggeris, saintifik) | 30 |
| Fakta "Did You Know?" | 30 |
| Amaran keracunan | 6 |
| Petunjuk teka silang kata, termasuk bilangan huruf dan rujukan halaman | 10 |
| Perkataan carian kata (word search), disahkan ada dalam grid dan arah yang betul | 24 |
| Rujukan silang halaman (passport, certificate, sources, answer key) | 15 |
| Padanan Rainbow Garden | 6 |
| Ayat promosi dan Rafflesia | 2 |

## Pembetulan yang dibuat

| # | Halaman | Sebelum | Selepas | Status | Sumber |
|---|---|---|---|---|---|
| 1 | 3–49 (46 halaman) | Kaki halaman: "Edition 2.0" | "Edition 3.0" | ❌ Tidak konsisten dengan nama fail | — |
| 2 | 4 | "Edition 2.0 was made using feedback…" | "Edition 3.0 was made…" | ❌ | — |
| 3 | 12 Heliconia | Bracts "look like a bird's crest" | Bracts berbentuk sepit. Nama Inggeris *lobster claw*; nama Melayu *sepit udang* bermaksud "prawn's claws" | ❓ Tiada sumber untuk "bird's crest" | NParks: *Heliconia rostrata* "Hanging Lobster's Claw"; *H. bihai* 'Lobster Claw' |
| 4 | 25 Moss Rose | Nama Melayu "Bunga Mawar Jepun" | "Bunga Ros Jepun" | ⚠️ Nama yang lazim digunakan ialah Ros Jepun | Nama tempatan *Portulaca grandiflora* di Malaysia: ros jepun (juga bunga pukul sepuluh) |
| 5 | 26 Ten O'Clock | Fakta umum tanpa kaitan dengan halaman 25 | "A close relative of the moss rose on page 25… open by mid-morning, which is how it got its name" | ⚠️ Kedua-dua halaman ialah genus *Portulaca*; dalam bahasa Melayu "pukul sepuluh" juga merujuk *P. grandiflora*. Fakta baharu menerangkan kaitan itu dengan jujur | Sama seperti #4 |
| 6 | 32 Flame Lily | Nama Melayu "Bunga Cakar Harimau" | "Bunga Kembang Sungsang" | ❌ "Cakar harimau" ialah terjemahan nama Inggeris, bukan nama Melayu | NParks *Gloriosa superba*: Tiger's Claws / Tiger Claw (Inggeris); nama Melayu tempatan: kembang sungsang |
| 7 | 32 Flame Lily | "…looking like a tiger's claw" | "…so in English it is also called tiger claw" | ⚠️ Dijelaskan semula supaya tepat | NParks (seperti di atas). Amaran keracunan (colchicine dalam semua bahagian) disahkan |

Semua suntingan menggunakan fon Nunito yang sama, dengan saiz, warna dan kedudukan asal. Tiada lukisan diubah.

## Disahkan tepat (contoh utama)

- Bunga raya ialah bunga kebangsaan Malaysia, dan 5 kelopaknya melambangkan 5 prinsip Rukun Negara.
- *Jasminum sambac* ialah bunga kebangsaan Indonesia dan Filipina.
- Vanila berasal daripada buah orkid. Terdapat puluhan ribu spesies orkid.
- Bougainvillea: bahagian berwarna ialah bract (daun khas), dan bunga sebenar ialah bunga putih kecil.
- *Epiphyllum oxypetalum* ialah kaktus yang berbunga pada waktu malam.
- Kenanga: bunga hijau bertukar kuning, dan minyaknya digunakan dalam minyak wangi.
- Kantan (*Etlingera elatior*) digunakan dalam asam laksa dan termasuk keluarga halia.
- Bunga telang: nasi biru, dan warnanya bertukar ungu apabila ditambah jus lemon.
- Tulip berasal dari Asia Tengah. Daffodil ialah bunga kebangsaan Wales dan beracun.
- *Lilium*: 6 bahagian seperti kelopak (tepal), dan amat beracun kepada kucing (ASPCA).
- "Daisy" berasal daripada "day's eye".
- *Allamanda*, *Euphorbia milii*, *Gloriosa superba* dan *Catharanthus roseus*: amaran sap dan racun disahkan.
- Daun teratai kalis air. Biji teratai digunakan dalam inti kuih bulan.
- Rafflesia ialah antara bunga tunggal terbesar di dunia.
- Teka silang kata: semua 10 jawapan muat dalam grid. Bilangan huruf dan rujukan halaman betul.
- Carian kata: semua 12 + 12 perkataan ada dalam grid, mengikut arah yang dinyatakan.

## Perlu tindakan anda (tidak diubah)

1. **Lukisan Moss Rose (halaman 25)** menunjukkan daun lebar. Daun *Portulaca grandiflora* sebenar kecil, tebal dan berbentuk jarum. Ini isu lukisan, bukan teks; pertimbangkan melukis semula daun dalam edisi akan datang.
2. **Flower Hunt Mission (halaman 44)** menyebut musim temperat (spring, autumn). Ini tidak salah, tetapi pembeli di Malaysia mungkin mendapatinya kurang relevan. Nota "Flower seasons vary around the world" sudah ada.
3. **Graf graphify** masih menggunakan nama lama. Jalankan `/graphify --update` jika mahu graf dikemas kini.
