# Audit Editorial: Tropical Fruits of Malaysia, Vol. 2 (Draf v1)

- **Tarikh audit:** 9 Disember 2026
- **Draf yang diaudit:** `Tropical_Fruits_of_Malaysia_Vol2_DRAFT.pdf`, 50 muka surat, US Letter
- **Draf asal tidak diubah.** Ia boleh dijana semula bila-bila masa dari commit `3575374` pada branch `ccr-e2ce679b-3z9si5`. Semua pembetulan akan dibuat sebagai versi baharu (v2).

**Label yang digunakan dalam dokumen ini:**

| Label | Maksud |
|---|---|
| ✅ DISAHKAN | Fakta ada sumber yang boleh dikesan, dan sumber itu menyokong ayat dalam buku. |
| ✏️ CADANGAN | Pembetulan yang dicadangkan. Belum dibuat. |
| 🔍 PERLU SEMAKAN | Fakta belum dapat disahkan dengan sumber utama. Ia tidak akan dicetak selagi belum disahkan. |
| 🙋 KEPUTUSAN ANDA | Perkara yang hanya anda boleh putuskan. Senarai penuh ada di Bahagian H. |

---

## A. Ringkasan

| Bahagian | Keadaan | Masalah utama |
|---|---|---|
| Kulit depan (m/s 1) | ❌ Belum siap | Masih ruang kosong. Menunggu gambar kulit berwarna. |
| Pembukaan (m/s 2–4) | 🟡 Hampir siap | Teks lesen perlu kelulusan anda. Julat umur perlu diselaraskan. |
| 30 halaman buah (m/s 5–34) | 🟡 Perlu pembetulan | Kotak "small colour reference" kosong tercetak di setiap halaman. 8 buah hanya ada 2 fakta. 11 fakta perlu dibetulkan atau disemak. |
| Aktiviti (m/s 35–40) | 🟢 Baik | Gambar kecil di halaman mengira mengandungi beberapa biji buah. |
| Kreatif (m/s 41–45) | 🟢 Baik | Manggi hanya muncul di 3 halaman. |
| Kuiz dan jawapan (m/s 46–47) | 🟢 Baik | Jawapan dijana dari data yang sama dengan aktiviti, jadi ia sepadan. Ia masih perlu disemak dengan mata sebelum terbit. |
| Rujukan dan penutup (m/s 48–50) | 🟡 Perlu pembetulan | Ayat "checked" dan "linked" lebih kuat daripada apa yang sebenarnya sudah disahkan. Tiada halaman hak cipta dan kredit. |

**Masalah paling penting (perlu dibetulkan sebelum terbit):**
1. **Kotak "small colour reference"** tercetak sebagai kotak bertitik kosong di Real Colours pada kesemua 30 halaman buah.
2. **Kelapa diberi lencana TRAVELLER,** tetapi faktanya sendiri menyatakan kelapa mungkin berasal dari rantau Indo-Malaya. Lencana dan fakta bercanggah.
3. **Empat fakta lemah atau tidak tepat:**
   - Nanas "Caribbean welcome" ialah cerita rakyat, bukan fakta yang disahkan.
   - Tarikh Josapine "1985" berkemungkinan salah. Ia mungkin tahun kacukan dibuat, bukan tahun dilancarkan.
   - Fakta mangga "national fruit" hanya bersumberkan Wikipedia.
   - Fakta jambu air yang pertama disemak pada spesies yang salah.
4. **Halaman 49 dan 50 mendakwa** setiap fakta sudah disemak dan dipautkan. Dakwaan ini belum benar sepenuhnya.
5. **Tiada halaman hak cipta, kredit dan maklumat penerbit.**

---

## B. Audit mengikut muka surat

### Muka surat 1: Kulit depan
- ❌ Masih ruang kosong. Prompt Canva untuk gambar berwarna sudah diberi.
- ✏️ Tajuk, subtajuk dan jenama akan dimasukkan dalam HTML supaya huruf tajam dan mudah dibaca sebagai thumbnail Etsy.

### Muka surat 2: This Book Belongs To
- ✅ Ruang nama, umur, tarikh mula, kotak lukisan, dan maskot Manggi.

### Muka surat 3: How to Use This Book
- ✅ Lima langkah: Colour, Read, Look, Trace, Stamp.
- 🙋 Ayat lesen "print as many copies as you need for your own family or one classroom" perlu kelulusan anda. Penyenaraian Etsy anda tidak menjual Classroom Licence berasingan.
- ✏️ Sebut julat umur sasaran di halaman ini. Prompt asal menyatakan 6–10, prompt editorial menyatakan 5–10.

### Muka surat 4: Hello from Malaysia
- ✅ Kiraan Native dan Traveller dalam teks dijana terus dari data buah.
- ✏️ Kiraan ini akan berubah jika lencana kelapa ditukar. Teks dijana semula secara automatik.

### Muka surat 5–34: 30 halaman buah

**Masalah susun atur yang berlaku di setiap halaman buah:**
- ✏️ Kotak bertitik "small colour reference" tercetak kosong. Ada dua pilihan:
  - (a) Buang kotak itu dan besarkan titik warna.
  - (b) Isi dengan versi kecil lukisan buah yang diwarnakan. Ini memerlukan lukisan berwarna untuk 30 buah, iaitu kerja Canva tambahan.
  - **Cadangan saya: (a).**
- ✏️ Medan baharu yang diminta dalam prompt editorial belum ada dalam reka letak: Family, Where it grows, How it grows, dan Malaysian Heritage Fact. Ruang lukisan sekarang kira-kira 56% tinggi halaman. Menambah 3–4 baris lagi akan mengecilkan lukisan. 🙋 Lihat Bahagian H, keputusan 1.

**Semakan fakta setiap buah:** lihat Bahagian C. Pembetulannya disenaraikan di Bahagian D.

### Muka surat 35: Match the Fruits (buah dengan nama Melayu)
- ✅ 8 buah. Kunci jawapan dijana dari data yang sama.
- ✏️ Semak semula dengan mata bahawa garis padanan tidak terlalu rapat untuk tangan kanak-kanak.

### Muka surat 36: Colour Challenge
- ✅ 6 buah, dengan titik Real Colours dan kotak tanda. Halaman ini bergantung pada warna Real Colours, jadi warna rambutan, nanas, tembikai, pisang, manggis dan salak mesti disahkan dahulu (lihat C).

### Muka surat 37: Count the Fruits
- 🟡 Setiap gambar kecil mengandungi beberapa biji buah, contohnya setandan dabai. Kanak-kanak mungkin mengira biji buah, bukan gambar.
- ✏️ Potong gambar kepada sebiji buah sahaja, atau ubah arahan supaya lebih jelas.

### Muka surat 38: Find the Hidden Fruits
- ✅ 10 buah disorok di antara daun. Kunci jawapan bertanda di muka surat 47.

### Muka surat 39: Word Search
- ✅ Grid 12×12 dengan 12 perkataan, melintang dan menurun sahaja, sesuai untuk umur 6–10. Grid yang sudah diselesaikan ada di muka surat 47.

### Muka surat 40: Match Fruits to Their Names (buah kurang dikenali)
- ✅ 8 buah. Kunci jawapan dijana dari data.

### Muka surat 41–42: Favourite Fruit dan Dream Fruit Garden
- ✅ Ruang lukisan yang besar.

### Muka surat 43: Fruit Passport
- ✅ 30 setem, setiap satu dengan nombor muka surat yang betul. Ciku ada di muka surat 11.

### Muka surat 44: Explorer Mission
- ✅ 10 tugasan.
- ✏️ Pastikan tiada tugasan yang meminta kanak-kanak makan buah tanpa orang dewasa.

### Muka surat 45: Certificate
- ✅ Sijil dengan empat buah di penjuru dan Manggi.

### Muka surat 46–47: Kuiz dan jawapan
- ✅ 10 soalan. Setiap jawapan merujuk muka surat yang menyokongnya.
- 🔍 Soalan 4 (ciku dan gula-gula getah) bergantung pada fakta Britannica, yang masih perlu disahkan. Lihat C, m/s 11.

### Muka surat 48: Glossary
- ✅ 12 istilah dalam bahasa mudah.
- ✏️ Tambah "Family" (famili tumbuhan) jika medan Family dimasukkan ke halaman buah.

### Muka surat 49: Research Sources
- ✏️ Ayat "Each fact in this book is linked to its source in our research list" perlu ditukar. Pautan sumber setiap fakta memang ada dalam spreadsheet penyelidikan, tetapi bukan semua fakta sudah disemak dengan sumber utama.
  - **Cadangan:** "Every fact has a listed source in our research file. Facts were checked in December 2026."
  - Ayat ini hanya boleh dicetak selepas semua item 🔍 selesai.
- ✏️ Tambah nota tatanama untuk dua kes: langsat dan duku (*Lansium* atau *Epicharis*), dan salak.

### Muka surat 50: Kulit belakang
- ✏️ "real facts checked by our team" perlu ditukar kepada "real facts from trusted sources", kerana dakwaan "checked by our team" belum boleh dibuktikan.
- ✅ "Also in the series: Flowers Coloring Book Vol. 1".

### Halaman yang tiada sama sekali
- ✏️ Halaman hak cipta dan kredit tiada. Kandungannya:
  - Hak cipta © 2026 Little Blooms by Legacy
  - Kebenaran mencetak
  - Kredit ilustrasi: "Illustrations made with the help of digital tools"
  - Tarikh semakan fakta
  - Ruang ISBN
- 🙋 Saya tidak akan mereka nama pengarang, kelayakan atau ISBN. Jika anda tiada ISBN, ruang itu akan dibuang.

---

## C. Laporan semakan fakta botani

**Piawai Native/Traveller:** julat asli (native range) dalam Kew POWO.
- **Native:** POWO menyenaraikan Malaya (Semenanjung Malaysia) atau Borneo sebagai julat asli.
- **Traveller:** selain daripada itu.
- **Kes istimewa:** kelapa. Asal usulnya masih diperdebatkan, jadi ia perlu kategori atau penjelasan khas.

**Status semakan:**
- POWO disekat oleh rangkaian sesi ini. Pada peringkat penyelidikan, nama dan julat asli disemak melalui Firecrawl (dari pelayan luar) dan sumber sekunder.
- Kredit Firecrawl sudah habis. Item 🔍 di bawah akan disemak semula sebaik kredit diisi semula.

| m/s | Buah | Nama saintifik | Status | Catatan |
|---|---|---|---|---|
| 5 | Durian | *Durio zibethinus* | ✅ nama · 🔍 1 fakta | Fakta "not picked, falls by itself" terlalu mutlak. Lihat D. |
| 6 | Rambutan | *Nephelium lappaceum* | ✅ | Ketiga-tiga fakta dari Morton. |
| 7 | Manggis | *Garcinia mangostana* | ✅ nama · ✏️ 1 fakta | Fakta Kemaman diambil dari Morton ("Kemaman, Malaya"). Kini ditulis lebih berhati-hati. Asal liar manggis masih diperdebatkan. |
| 8 | Langsat | *Lansium parasiticum* | 🔍 tatanama | POWO mungkin kini menerima *Epicharis parasitica*. 🙋 Pilih satu nama dan tambah nota. |
| 9 | Duku | *Lansium parasiticum* | 🔍 tatanama | Sama seperti langsat. |
| 10 | Cempedak | *Artocarpus integer* | ✅ · ✏️ 2 fakta sahaja | Perlu fakta ketiga. Calon: cempedak goreng (rujukan budaya). |
| 11 | Ciku | *Manilkara zapota* | ✅ | Chicle dan gula-gula getah dari Britannica. |
| 12 | Pisang | *Musa* | ✏️ 2 fakta sahaja · ✏️ 1 fakta | Pisang pertama kali ditanam di Asia Tenggara **dan New Guinea**. Ayat sekarang tidak lengkap. |
| 13 | Betik | *Carica papaya* | ✅ | Fakta Melaka dari Morton. |
| 14 | Nanas | *Ananas comosus* | ✏️ 2 fakta | Josapine "1985" perlu disemak, kerana tahun pelancaran mungkin 1996. "Caribbean welcome" ialah cerita rakyat, jadi perlu diganti. |
| 15 | Mangga | *Mangifera indica* | ✏️ 1 fakta · ✏️ 2 fakta sahaja | Fakta "national fruit" hanya bersumberkan Wikipedia, jadi perlu diganti. |
| 16 | Jambu batu | *Psidium guajava* | ✅ · ✏️ 2 fakta sahaja | |
| 17 | Belimbing | *Averrhoa carambola* | 🔍 2 item | "Fruits all year round in Malaysia" perlu disemak dengan Morton. Nota buah pinggang perlu sumber perubatan, atau dibuang. |
| 18 | Buah naga | *Selenicereus undatus* | 🔍 1 fakta | "Came to Malaysia in 1999" perlu disemak dengan kertas PMC. |
| 19 | Tembikai | *Citrullus lanatus* | ✅ · ✏️ 2 fakta sahaja | |
| 20 | Kelapa | *Cocos nucifera* | ❌ percanggahan · ✏️ 2 fakta sahaja | Lencana TRAVELLER bercanggah dengan fakta tentang asal Indo-Malaya. |
| 21 | Limau bali | *Citrus maxima* | ✅ · nota | POWO menyatakan ia diperkenalkan, Morton menyatakan ia asli. Buku ikut POWO dan perlu menyebutnya dalam nota tatanama. |
| 22 | Kuini | *Mangifera odorata* | 🔍 status | Asal kuini tidak diketahui dan ia mungkin kacukan. "Introduced from Indo-China" perlu disemak dengan POWO. |
| 23 | Jambu air | *Syzygium samarangense* | ❌ 1 fakta | Fakta 1 ("north-east India to the Pacific") datang dari semakan spesies yang salah. Ia tidak akan dicetak sehingga disahkan dengan POWO. |
| 24 | Salak | *Salacca zalacca* | ✅ | Ada salak tempatan Malaysia (*S. glabrescens*). Lukisan menunjukkan *S. zalacca*. |
| 25 | Pulasan | *Nephelium ramboutan-ake* | ✅ | |
| 26 | Mata kucing | *Dimocarpus longan* subsp. *malesianus* | ✅ | |
| 27 | Dabai | *Canarium odontophyllum* | ✅ · ✏️ 2 fakta sahaja | Sumber "Borneo's black olive" ialah laman komersial. Cari sumber yang lebih baik. |
| 28 | Tarap | *Artocarpus odoratissimus* | ✅ | Fakta NSF tentang dua jenis tarap yang dikenal pasti orang Borneo memang menarik. |
| 29 | Bambangan | *Mangifera pajang* | ✅ · ✏️ 2 fakta sahaja | Nonsom bambangan (Borneo Post) menjadi calon Heritage Fact. |
| 30 | Sentul | *Sandoricum koetjape* | 🔍 status | Julat asli perlu disemak dengan POWO. |
| 31 | Kedondong | *Spondias dulcis* | ✅ · ✏️ 2 fakta sahaja | |
| 32 | Durian belanda | *Annona muricata* | ✅ | |
| 33 | Markisa | *Passiflora edulis* | 🔍 1 fakta | Fakta Cameron Highlands bersumberkan PROSEA, yang disekat. Perlu disemak. |
| 34 | Nona | *Annona squamosa* | ✅ · ✏️ 2 fakta sahaja | |

**Ringkasan:**
- **18 buah** tiada isu fakta.
- **11 fakta** perlu dibetulkan atau disemak.
- **11 buah** perlu fakta tambahan untuk mencapai 3 fakta. Ini termasuk 3 buah yang fakta lemahnya akan dibuang.
- **Warna Real Colours** untuk 12 buah masih bertanda "verify" dalam spreadsheet.

---

## D. Senarai pembetulan untuk 30 buah (cadangan, belum dibuat)

| m/s | Buah | Teks sekarang | Cadangan |
|---|---|---|---|
| 5 | Durian | "A ripe durian is not picked. It falls from the tree by itself!" | "Most ripe durians fall from the tree by themselves, so farmers collect them from the ground." 🔍 Disemak dengan Morton. |
| 7 | Manggis | "Wild mangosteen trees grow in the forests of Kemaman, Terengganu." | "Some people think mangosteen first grew wild in the forests of Kemaman, Terengganu." |
| 8–9 | Langsat/Duku | *Lansium parasiticum (also called Epicharis parasitica)* | 🙋 Satu nama sahaja di halaman, dan nama kedua dalam nota tatanama di m/s 49. |
| 12 | Pisang | "People first grew bananas in Southeast Asia." | "People first grew bananas in Southeast Asia and New Guinea, thousands of years ago." Tambah fakta ketiga: jantung pisang. |
| 14 | Nanas | "Josapine is Malaysia's own pineapple. MARDI created it in 1985." | "Josapine is Malaysia's own pineapple, bred by MARDI from two older kinds." Tahun dibuang sehingga disahkan. |
| 14 | Nanas | "In the Caribbean, a pineapple by the door meant 'welcome'." | Ganti dengan fakta Morton yang disahkan, contohnya: "A pineapple plant usually grows just one fruit at a time." 🔍 |
| 15 | Mangga | "Mango is the national fruit of India, Pakistan and the Philippines." | Ganti dengan fakta dari Morton atau Britannica tentang sejarah mangga yang ditanam lebih 4,000 tahun. 🔍 |
| 17 | Belimbing | Nota buah pinggang | Kekalkan dengan sumber perubatan yang disemak semula (kertas PubMed tentang carambola dan pesakit buah pinggang), atau buang. |
| 20 | Kelapa | Lencana TRAVELLER | 🙋 Tukar kepada lencana ketiga "OLD FRIEND", atau kepada NATIVE dengan ayat "Its first home is still debated". |
| 23 | Jambu air | Fakta 1 | Ganti dengan fakta julat asli dari POWO yang sudah disemak, atau fakta tentang bentuk loceng. 🔍 |
| 10, 16, 19, 20, 27, 29, 31, 34 | 8 buah | 2 fakta | Tambah fakta ketiga yang bersumber. Elakkan fakta berulang antara halaman, contohnya "cousin of…" yang sudah digunakan 5 kali. |
| Semua | | Kotak "small colour reference" | Buang (cadangan a). |

**Fakta berulang yang perlu dikurangkan:** ayat "It is a cousin of…" muncul pada cempedak, tarap, mangga, pulasan dan nona. Saya cadangkan mengekalkannya di 2–3 halaman sahaja dan memindahkan konsep ini ke halaman baharu "Fruit Families" (lihat E).

---

## E. Cadangan penambahbaikan pendidikan

**Malaysian Heritage Fact.** Hanya untuk buah yang ada sumber. Calon sedia ada:

| Buah | Heritage Fact | Sumber |
|---|---|---|
| Dabai | Direndam dalam air suam sebelum dimakan | PMC |
| Bambangan | Nonsom bambangan, jeruk tradisional Sabah | Borneo Post |
| Tarap | Orang Borneo mengenal pasti dua jenis tarap sebelum saintis | NSF |
| Rambutan | Nama berasal dari "rambut" | Morton |
| Jambu air | "Air" kerana buahnya berair | PRPM DBP |
| Cempedak | 🔍 Cempedak goreng | Perlu sumber |
| Durian | 🔍 Tempoyak | Perlu sumber |

Ayat Heritage Fact tidak akan menyatakan sesuatu amalan dilakukan di seluruh Malaysia, kecuali jika sumber menyatakannya.

**Halaman tambahan yang dicadangkan.** Ia hanya dibuat jika jumlah muka surat boleh berubah (🙋 keputusan 1):

| Cadangan | Nilai pembelajaran | Cadangan saya |
|---|---|---|
| Native vs Traveller (peta asal buah) | Tinggi. Menerangkan lencana yang ada di setiap halaman. | ✅ Buat |
| From Flower to Fruit | Tinggi. Menyambung Vol. 1 (bunga) dengan Vol. 2 (buah). | ✅ Buat |
| Fruit Families | Sederhana. Menggantikan fakta "cousin" yang berulang. | ✅ Buat |
| What's Inside the Fruit (biji, isi, kulit) | Sederhana. Bertindih dengan glosari. | Boleh digabung dengan Flower to Fruit |
| Seed Discovery, Ripening | Rendah. Bertindih dengan halaman buah. | ❌ Tidak perlu |

---

## F. Kunci jawapan dan rujukan

- **Kunci jawapan** (m/s 47) dijana dari data dan fungsi yang sama dengan halaman aktiviti, jadi ia sentiasa sepadan. Ia akan disemak semula dengan mata selepas semua pembetulan.
- **Soalan kuiz** yang bergantung pada fakta 🔍 akan diganti jika fakta itu tidak dapat disahkan.
- **Rujukan:** spreadsheet `RESEARCH_30_FRUITS.xlsx` sudah mengandungi URL sumber bagi setiap fakta. Versi v2 akan menambah:
  - Lajur status: Disahkan / Perlu semakan
  - Tarikh semakan
  - Nota tatanama

---

## G. PDF cetak

PDF akhir dalam saiz US Letter dan A4 akan dihasilkan **selepas** semua item ❌ dan 🔍 selesai dan kulit depan siap.

---

## H. Perkara yang memerlukan keputusan anda

1. **Jumlah muka surat dan reka letak halaman buah.** Pilihannya:
   - (a) Kekal 50 muka surat. Tambah baris pendek "Family" dan "Grows on: tree / vine / palm / cactus", serta Heritage Fact pada buah yang ada sumber sahaja.
   - (b) Tambah 2–4 halaman pendidikan, menjadi 52–54 muka surat. Penyenaraian Etsy perlu ditukar daripada "50 pages".
2. **Lencana kelapa:** OLD FRIEND (lencana ketiga) atau NATIVE dengan nota.
3. **Nama saintifik langsat dan duku:** *Lansium parasiticum* atau *Epicharis parasitica*.
4. **Teks lesen** di m/s 3.
5. **Ejaan:** UK ("colour") dalam buku, US ("coloring") dalam penyenaraian Etsy. Kedua-duanya boleh dikekalkan, atau diseragamkan.
6. **Julat umur:** 6–10 (prompt asal) atau 5–10 (prompt editorial).
7. **Halaman hak cipta dan kredit:** nama pengarang atau editor yang mahu dipaparkan, dan sama ada anda ada ISBN. Saya tidak akan mereka maklumat ini.
8. **Kulit depan:** menunggu gambar berwarna dari Canva.

**Belum boleh diisytiharkan sedia untuk terbit.** Masih ada 1 percanggahan, 11 fakta yang perlu dibetulkan atau disemak, warna yang perlu disahkan, dan halaman yang belum ada (kulit depan, hak cipta).

---

## Status v2 (9 Disember 2026, selepas pembetulan)

Draf v2 dibina sebagai `output/Tropical_Fruits_of_Malaysia_Vol2_DRAFT_v2.pdf`. Draf v1 dikekalkan di sebelahnya dan tidak ditimpa.

**Keputusan lalai yang saya ambil.** Soalan kepada anda tergendala, jadi saya pilih yang berikut. Setiap satu boleh ditukar:
- **Jumlah muka surat:** kekal 50. Medan baharu (Family, Grows on, First grew wild in) dimasukkan ke dalam halaman buah.
- **Kelapa:** kekal TRAVELLER. POWO menyenaraikan Malaya dan Borneo sebagai "introduced", jadi lencana itu betul. Fakta yang bercanggah sudah diganti.
- **Langsat dan duku:** *Epicharis parasitica*, ikut POWO. Nama lama disebut dalam nota di m/s 49.
- **Julat umur:** tidak dicetak dalam buku. Ia hanya dinyatakan dalam penyenaraian Etsy.
- **Ejaan:** UK dalam buku ("colour"). Penyenaraian Etsy kekal US.

**Masalah yang sudah dibetulkan:**

| Masalah | Status |
|---|---|
| Kotak "small colour reference" kosong pada 30 halaman | ✅ Dibuang |
| Percanggahan lencana kelapa | ✅ Diselesaikan ikut POWO |
| 11 fakta lemah atau tidak tepat | ✅ Diganti atau dilembutkan, semuanya bersumber |
| 11 buah dengan 2 fakta sahaja | ✅ Kesemua 30 buah kini ada 3 fakta |
| Medan Family, Grows on, First grew wild in | ✅ Ditambah |
| Malaysian Heritage Fact | ✅ 10 buah |
| Dakwaan "checked by our team" di m/s 49–50 | ✅ Ditukar kepada ayat yang jujur |
| Hak cipta, kebenaran dan kredit ilustrasi | ✅ Ditambah di m/s 49 |
| Manggi hanya muncul di 3 halaman | ✅ Kini juga di m/s 4 dan 46 |
| Arahan m/s 37 | ✅ Dijelaskan |
| Glosari | ✅ Ditambah "Family" dan "Heritage" |

Semakan automatik: 50 muka surat, saiz US Letter, tiada teks melimpah.

## H. Perkara yang masih memerlukan keputusan anda (dikemas kini)

1. **Kulit depan (m/s 1):** menunggu gambar berwarna dari Canva. Ini satu-satunya halaman yang belum siap.
2. **Lima sumber lemah:** cempedak goreng, Cameron Highlands, bunga buah naga, kedondong dengan cecah, dan isi biji dabai. Butirannya di `FACT_CHECK.md` Bahagian 3. Terima sumber ini, atau minta saya cari sumber yang lebih kukuh.
3. **Teks lesen** di m/s 3 dan 49: "your own family or one classroom".
4. **Nama di halaman kredit:** sekarang hanya "Little Blooms by Legacy". Beritahu saya jika anda mahu nama pengarang atau editor. Tiada ISBN dicetak; tambah hanya jika anda memilikinya.
5. **Halaman pendidikan tambahan** (Native vs Traveller, From Flower to Fruit): belum ditambah, kerana buku dikekalkan 50 muka surat.
6. **Warna Real Colours:** belum disahkan satu demi satu dengan foto. Kini ia dilabel sebagai cadangan.

**Belum sedia untuk terbit:** kulit depan belum siap, dan perkara 2–4 menunggu persetujuan anda. Selepas itu, PDF akhir dalam saiz US Letter dan A4 akan dihasilkan.
