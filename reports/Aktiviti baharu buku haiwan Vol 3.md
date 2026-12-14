# Bina semula p35–p48 sebagai Jejak Renjer Hutan

Bahagian aktiviti baharu yang paling sesuai untuk *Rainforest Animals of Malaysia* Vol. 3 ialah **sebelas halaman aktiviti bertahap (p35–p45), diikuti Pasport (p46), Sijil Renjer (p47) dan Kunci Jawapan (p48)**. Kesemuanya dibina daripada 30 lukisan garis sedia ada dan bentuk vektor ringkas. Gabungannya: padanan bayang dan gambar dekat, kira dan cari, dua maze (mudah dan sukar), anak panah "siapa makan apa", isihan siang atau malam, sambung titik, lukis separuh lagi, lapisan hutan, carian perkataan dan "Juara Rekod Malaysia". Susunan ini memenuhi empat format teras yang dijual dalam buku aktiviti haiwan di Etsy dan KDP (maze, carian perkataan, sambung titik, kira/I-spy), dan menambah tiga isihan sains yang jarang ada dalam tajuk pesaing ([BookBolt](https://old.bookbolt.io/?p=3895); [Etsy 4521306041](https://www.etsy.com/listing/4521306041/rainforest-animals-activity-book-for)). Setiap halaman membawa lencana daun: satu daun untuk umur 4–6, dua daun untuk 6–8, tiga daun untuk 8–10. Dengan itu tajuk utama "ages 4–8" kekal, tetapi buku masih ada cabaran untuk umur 10. Tiga keputusan reka bentuk menentukan kualiti bahagian ini. Pertama, **tiada aktiviti menggunakan lukisan kuang raya atau katak terbang** kerana kedua-duanya masih salah dari segi sains. Kedua, **semua fakta dalam aktiviti diambil daripada jadual data yang membawa status pengesahan**, dan binaan mesti gagal jika fakta yang belum disahkan masuk ke halaman cetak. Ketiga, **p48 dijana daripada fungsi `key()` setiap aktiviti**, bukan disusun dengan tangan. Kos perubahan ini ialah halaman misi (p45 lama) dicantumkan ke dalam sijil, kuiz bertulis (p47 lama) digugurkan, dan teks pada p3 serta p50 mesti ditulis semula. Kaveat utama: kebanyakan fakta tambahan untuk isihan siang/malam dan juara rekod hanya disokong petikan hasil carian (snippet), jadi senarai semakan sebelum cetak dalam laporan ini wajib diselesaikan dahulu.

Nota bahasa dan istilah: huraian ditulis dalam Bahasa Melayu, tetapi teks halaman yang dicadangkan dikekalkan dalam bahasa Inggeris kerana buku ini dalam bahasa Inggeris. Status sumber ditulis seperti berikut. **v1** bermaksud URL sudah ada dalam `data/facts_v1.py` dan dakwaan sepadan dengannya. **full page** bermaksud halaman sumber dibuka sepenuhnya dalam audit lepas. **snippet** bermaksud hanya petikan hasil carian dilihat. **[book]** bermaksud dakwaan hanya wujud dalam medan `habitat`/`eats`/`active` dalam `data/animals.py` tanpa URL. Rujukan kod menggunakan laluan tempatan: `EP` = `books/vol3_rainforest_animals/tools/extra_pages.py`.

## Bahagian lama berfungsi tetapi hambar, jadi 10 halaman diganti dan 4 dibina semula

Kesemua jawapan pada p48 Edisi 3.1 adalah betul. Kelemahannya terletak pada bentuk aktiviti. Empat halaman (p36, p37, p38, p40) menggunakan semula adegan penuh lengkap dengan daun pada saiz lakaran kecil kira-kira 17–46 mm. Akibatnya kanak-kanak mengira daun, bukan haiwan. Dua halaman menggunakan mekanik "lukis garis" yang sama (p35 dan p40). p42 mengulang p2 ("draw yourself"). p47 ialah kuiz bertulis sepenuhnya, jadi sukar untuk umur 4–6. Ikon tapak kaki p35 dan pokok "lolipop" p43 pula ialah SVG yang dilukis kasar (`EP:151–168`, `EP:394–410`). Tapak kaki enggang juga bukan tanda yang biasa ditemui di hutan.

Analisis teknikal menunjukkan ada satu langkah kecil yang membuka hampir semua aktiviti baharu: **mengasingkan haiwan daripada latar**. Prototaip dibina dengan skimage dan scipy (tutup morfologi, isi lubang, kekalkan komponen terbesar, kemudian `binary_opening(6)` untuk memotong batang nipis). Hasilnya lukisan garis tanpa latar yang cukup bersih untuk dicetak bagi **rama-rama atlas, Rajah Brooke, kubung dan tenggiling**. Keluang pula memerlukan satu segi empat padam secara manual untuk membuang dahan. Lukisan yang memeluk pokok (harimau, kera hantu, ungka, beruang madu) tidak dapat diasingkan secara automatik. Untuk haiwan itu, jalan keluarnya ialah **potongan bulat kepala ("medalion")** daripada fail sumber 2400 px, yang tajam pada saiz 20–30% potongan. Kesemua aktiviti di bawah hanya menggunakan dua jenis aset ini, iaitu ikon terasing dan medalion, ditambah bentuk vektor. Anggaran kerja untuk jadual `ISOLATE` (lelaran, segi empat padam dan titik benih bagi setiap slug) ialah kira-kira setengah hari.

Rangka halaman tetap tidak berubah. Kawasan kandungan ialah 184 × 274 mm pada A4. Latar putih. Fon ialah Baloo 2 dan Andika, dan nama fon dalam SVG mesti ditulis `'Baloo 2'` bertanda petik supaya tidak jatuh kepada fon lain. Setiap halaman melalui `page()`. `build_book.py` menegaskan 50 halaman tepat, dan US Letter dihasilkan dengan menskala A4 sebanyak 0.94 (`to_letter.py`). Oleh itu semua saiz minimum di bawah direka 6% lebih besar.

## Sebelas aktiviti, pasport, sijil dan kunci mengisi empat belas halaman

Jadual ringkasan berikut menunjukkan susunan halaman. Urutannya bergerak dari mudah ke sukar, dan dua halaman berturut-turut tidak menggunakan mekanik yang sama.

| Hlm | Aktiviti (tajuk halaman) | Seni yang digunakan | Lencana | Kemahiran |
|---|---|---|---|---|
| 35 | Shadows & Close-ups | 4 bayang (rama-rama atlas, Rajah Brooke, kubung, keluang) + 4 potongan dekat (belang harimau, sisik tenggiling, mata kera hantu, casque enggang) | 1 daun atas / 2 daun bawah | Diskriminasi visual |
| 36 | Count the Rainforest Animals | Ikon terasing: rama-rama atlas, Rajah Brooke, kubung, tenggiling, keluang | 1 daun (+ bonus 2 daun) | Mengira dan kardinaliti hingga 10 |
| 37 | Maze 1: Help the Pangolin Find Termites | Ikon tenggiling + busut anai-anai vektor | 1 daun | Visual-motor, kawalan garis |
| 38 | Who Eats What? | 6 medalion (enggang, tenggiling, serindit, beruang madu, tapir, keluang) + 6 ikon makanan vektor | 2 daun (+ baris bonus 3 daun) | Mengelas mengikut diet; konvensyen anak panah rantai makanan |
| 39 | Day or Night? | 8 medalion (kongkang, kera hantu, kubung, tenggiling; orang utan, siamang, ungka tangan putih, cicak terbang) + ikon matahari/bulan | 2 daun | Mengelas; adaptasi malam |
| 40 | Dot-to-Dot: Rajah Brooke's Birdwing | Garis luar Rajah Brooke, titik 1–30, garis dalaman kelabu pudar | 2 daun | Urutan nombor, kawalan garis |
| 41 | Draw the Other Half: Atlas Moth | Separuh kiri rama-rama atlas terasing + grid pembantu | 2 daun | Simetri, penaakulan ruang |
| 42 | Rainforest Layers: Who Lives Where? | 4 jalur vektor + 8 medalion | 3 daun | Habitat dan lapisan hutan hujan |
| 43 | Word Search | Teks sahaja (12 × 12) | 2 daun / 3 daun | Pendedahan kosa kata, pengimbasan |
| 44 | Maze 2: Help Dad Hornbill Bring Figs | Ikon atau medalion enggang + pokok bersarang vektor | 3 daun | Perancangan, visual-motor |
| 45 | Record Breakers of Malaysia | 8 kad juara, setiap satu dengan 3 medalion pilihan | 3 daun | Membaca, perbandingan |
| 46 | Rainforest Passport (dikekalkan, dipindah dari p44) | 30 bulatan cop | semua | Ganjaran, menjejak kemajuan |
| 47 | Junior Rainforest Ranger Certificate (dengan penjejak misi) | 4 gambar penjuru (versi terasing) + 11 daun penjejak | semua | Ganjaran; ikrar pemuliharaan |
| 48 | Answer Key | Dijana daripada `key()` setiap aktiviti | – | Untuk orang dewasa |

Lencana daun menggantikan edisi umur berasingan. Penjual di Etsy dan dalam buku cetak menggunakan tiga cara untuk meliputi julat umur yang luas: edisi berasingan 4–6 dan 7–10, tahap bernombor dalam satu format (contohnya sambung titik 1–5 hingga 1–25), atau dua versi halaman yang sama ([Etsy 4633883660](https://www.etsy.com/listing/4633883660); [Blackwell's/Engage Books](https://blackwells.co.uk/bookshop/product/Animal-Connect-the-Dots-for-Kids-Ages-4-8-Dot-to-Dot-Activity-Book-for-Kids-with-5-Difficulty-Levels-1-5-1-10-1-15-1-20-1-25-Animal-Dot-to-Dot-Puzzles-by-Engage-Books/9781774761144)). Dalam bahagian 14 halaman, lencana yang kelihatan pada setiap halaman ialah penyelesaian paling jimat. Tiada data A/B yang membandingkan lencana dengan edisi berasingan, jadi ini pertimbangan reka bentuk, bukan dapatan.

Dari segi bukti pendidikan, tiada satu pun aktiviti kertas mempunyai bukti ujian terkawal yang kukuh. Yang paling disokong ialah maze dan padanan visual. Panduan terapi cara kerja (OT) NHS mengesyorkan padanan, "odd one out" dan cari beza untuk persepsi visual ([West Suffolk NHS](https://www.wsh.nhs.uk/CMS-Documents/Services/paediatric-occupational-therapy-pre-school-resourc/e.-Visual-Perception-Skills.pdf)). Maze pula digambarkan sebagai aktiviti visuomotor ([AboutKidsHealth](https://www.aboutkidshealth.ca/visuomotor-skills)). Mengira, mengelas mengikut diet dan habitat disokong oleh kurikulum, bukan oleh kajian lembaran kerja: KSSR Tahun 2 Haiwan ([salinan RPT guru](https://docs.google.com/document/d/1jJOpgA20rdQh-G49bzhjmVib0UHun1ix/export?format=pdf)), NGSS K-LS1-1 ([CDE](https://www2.cde.ca.gov/cacs/id/web/28966)) dan Head Start ELOF ([Head Start](https://headstart.gov/school-readiness/effective-practice-guides/counting-cardinality-know)). Carian perkataan paling lemah: "I know of no research that supports the use of word searches" ([Reading Rockets](https://www.readingrockets.org/blogs/sound-it-out/are-word-searches-waste-instructional-time)). Oleh itu penyenaraian Etsy patut menulis "practises", bukan "proven to improve".

## Setiap halaman dibina daripada lukisan sedia ada dan disahkan oleh kod

Bahagian ini memperincikan setiap halaman: aktiviti, seni, lencana, kemahiran, fakta dan status pengesahannya, cara binaan dan pengesahan, serta isi kunci p48. Prinsip asasnya ialah **satu jadual data aktiviti** (contohnya `ACT_FACTS`). Setiap baris dalam jadual itu menyimpan slug, nilai (makanan, lapisan, siang/malam, juara), URL dan medan `status`. Kunci p48 dan halaman aktiviti membaca jadual yang sama, jadi jawapan tidak boleh tersasar daripada soalan.

### p35 Shadows & Close-ups: dua tahap padanan pada satu halaman

Separuh atas (1 daun) ialah empat bayang kelabu cerah dengan garis luar hitam. Kanak-kanak melukis garis dari bayang ke haiwan bernama. Bayang ini dibina daripada rama-rama atlas, Rajah Brooke, kubung dan keluang, empat ikon yang paling bersih dalam prototaip. Separuh bawah (2 daun) ialah empat potongan dekat dalam bingkai bulat: belang harimau, sisik tenggiling, mata kera hantu dan casque enggang. Kanak-kanak memadankan setiap potongan dengan nama haiwan. Kemahiran yang dibina ialah diskriminasi visual. Halaman ini menggabungkan dua mekanik padanan lama (p35 dan p40) menjadi satu halaman supaya mekanik itu tidak berulang.

Fakta yang digunakan hanyalah nama dan bentuk badan. Kapsyen "Did you know?" bagi tahap kedua dihadkan kepada dua fakta yang sudah disemak. Yang pertama: sisik tenggiling dibuat daripada bahan yang sama dengan kuku manusia. Fakta ini disahkan betul dalam audit lepas dan disokong National Geographic serta LiveScience (snippet) ([National Geographic](https://www.nationalgeographic.com/animals/mammals/facts/sunda-pangolin)). Yang kedua: mata kera hantu tidak boleh bergerak, jadi ia memusingkan kepala "like an owl" (snippet) ([NEPC](https://neprimateconservancy.org/?p=67081)). Fakta casque enggang tidak dijadikan kapsyen kerana URL Cincinnati Zoo belum dibuka.

Binaan: bayang = topeng `ISOLATE` diisi kelabu kira-kira 25–35% dengan garis luar pepejal. Ini cadangan untuk menjimatkan toner, dan mesti diuji cetak kerana tiada bukti ulasan tentangnya. Pengesahan: nisbah komponen terbesar ≥ 0.8 (amaran automatik jika ada daun yang melekat), dan susunan rawak menggunakan benih tetap melalui `match_page()` (`EP:171`) yang memulangkan kunci. **Kunci p48:** pasangan nombor–huruf bagi kedua-dua separuh.

### p36 Count the Rainforest Animals: ikon bersih menggantikan adegan penuh

Lima jenis ikon terasing ditabur di seluruh halaman dalam bentuk I-spy. Setiap jenis berjumlah antara 2 dan 8, dengan jumlah yang tidak sama antara satu sama lain. Di bawahnya ada baris "How many?" dengan petak jawapan. Bonus 2 daun meminta jumlah keseluruhan dan carta tali (tally). Had 10 bagi setiap jenis mengikut norma perkembangan: kebanyakan kanak-kanak 4 tahun mengira hingga 5, sesetengahnya hingga 10 ([University of Nevada Extension](https://extension.unr.edu/4h/pub.aspx?PubID=2452)), dan kanak-kanak 5 tahun mengira dengan tepat hingga 10, kemudian hingga 30 ([UVA VKRP](https://vkrp.virginia.edu/content/pdfs/VKRP_COUNTINGCARD_5_2_SVL.pdf)). Ini membetulkan masalah p37 lama, iaitu baris 7 dan 8 yang dibalut menjadi 6+1 dan 6+2.

Halaman ini tidak bergantung pada sebarang fakta. Binaan: penempatan Poisson-disc dengan jarak minimum antara ikon, dan ikon dikekalkan tegak supaya kanak-kanak 4 tahun tidak keliru. Pengesahan: assert bahawa bilangan setiap slug yang diletakkan sama dengan kiraan dalam kunci, tiada kotak sempadan bertindih, dan semua ikon berada dalam kawasan 184 × 274 mm. **Kunci p48:** lima nombor dan jumlah bonus.

### p37 Maze 1: tenggiling mencari busut anai-anai

Ini maze mudah (1 daun). Ikon tenggiling di pintu masuk, dan busut anai-anai vektor (kon bulat) di pintu keluar. Grid kira-kira 6 × 6 sel dengan laluan ≥ 11 mm lebar pada A4 (≥ 10 mm selepas skala Letter), dan hanya 1–3 titik keputusan pada laluan penyelesaian. Parameter ini ialah inferens daripada norma kawalan garis. Garis lurus dan bulatan dikuasai sekitar umur 3, manakala bentuk pepenjuru datang kemudian ([Somerset NHS FT](https://www.somersetft.nhs.uk/children-and-young-peoples-therapy-service/pre-writing-activities/)). Tiada sumber berwibawa menetapkan kerumitan maze mengikut umur.

Fakta yang digunakan: tenggiling makan semut dan anai-anai (v1) ([World Animal Protection](https://www.worldanimalprotection.org/latest/blogs/facts-about-pangolins/)). Status: SAFE. Binaan: penjana "recursive backtracker" dalam SVG. Pengesahan: BFS membuktikan tepat satu penyelesaian, dan kiraan simpang pada laluan penyelesaian dikekang kepada ≤ 3 (jana semula dengan benih lain jika gagal). **Kunci p48:** maze kecil dengan laluan penyelesaian dilukis.

### p38 Who Eats What?: anak panah dari makanan ke pemakan

Enam ikon makanan vektor (buah ara, daun, bunga/madu bunga, semut/anai-anai, sarang lebah madu, buah) di sebelah kiri. Enam medalion haiwan di sebelah kanan. Kanak-kanak melukis anak panah **dari makanan ke haiwan**, dan petunjuk dicetak pada halaman: "→ means 'is food for'". Keluang mendapat dua anak panah (buah dan madu bunga), jadi kunci tidak menyiratkan diet tunggal. Baris bonus 3 daun ialah rantai tiga pautan dalam kotak perkataan: flower → insect → orchid mantis.

Reka bentuk ini mengelak tiga salah tanggapan yang didokumenkan. Pertama, murid membaca anak panah sebagai "eats" ([Oak National Academy](https://www.thenational.academy/teachers/programmes/science-primary-ks2/units/more-about-food-chains/lessons/simple-food-chains)). Kedua, mereka melukis anak panah dari pemangsa ke mangsa ([Oak, creating food chains](https://www.thenational.academy/teachers/programmes/science-primary-ks2/units/more-about-food-chains/lessons/creating-food-chains)). Ketiga, pengeluar (tumbuhan) sering ditinggalkan ([Harvard Arboretum](https://arboretum.harvard.edu/wp-content/uploads/2020/07/Energy-flow-misconceptions.pdf)). Setiap rantai bermula dengan tumbuhan atau serangga. **Tiada satu pun daripada 30 haiwan menjadi makanan haiwan lain di halaman ini.** Mengelas haiwan mengikut diet ialah kandungan KSSR Tahun 2.

| Pautan | Status | Sumber |
|---|---|---|
| figs → rhinoceros hornbill | v1, snippet; SAFE | [World Land Trust](https://www.worldlandtrust.org/species/rhinoceros-hornbill/) |
| ants & termites → Sunda pangolin | v1; SAFE | [World Animal Protection](https://www.worldanimalprotection.org/latest/blogs/facts-about-pangolins/) |
| nectar → blue-crowned hanging parrot | v1; SAFE | [NParks](https://www.nparks.gov.sg/florafaunaweb/fauna/2/6/268) |
| honey → sun bear | v1, snippet; SAFE | [National Geographic](https://www.nationalgeographic.com/animals/mammals/facts/sun-bear) |
| leaves → Malayan tapir | v1, snippet; SAFE | [Mongabay](https://news.mongabay.com/2016/09/black-white-and-unique-the-malayan-tapir-struggles-for-recognition/) |
| fruit and nectar → large flying fox | v1; SAFE-after-check (ADW disekat dalam sesi ini) | [ADW](https://animaldiversity.org/accounts/Pteropus_vampyrus/) |
| flower → insect → orchid mantis (bonus) | v1; SAFE | [Live Science](https://www.livescience.com/41605-predator-lures-prey-by-mimicking-flowers.html) |

Binaan: susunan dua lajur dengan susunan rawak di lajur kanan. Pengesahan: kunci dibaca daripada `ACT_FACTS`, dan assert menolak sebarang baris yang statusnya bukan SAFE. **Kunci p48:** senarai "fig → 3, leaf → 5 …" dengan nota bahawa keluang mempunyai dua jawapan betul.

### p39 Day or Night?: isihan dengan hanya haiwan yang bersumber

Lapan medalion. Di bawah setiap satu ada ikon matahari dan bulan untuk ditanda. Bonus 2 daun: "Night animals often have big ___" (jawapan: eyes). Kemahiran: mengelas, dan memperkenalkan adaptasi malam. Dua kategori sahaja digunakan. Haiwan yang aktif "siang dan malam" (beruang madu, gajah, harimau kumbang) tidak dimasukkan kerana ia akan menjadikan permainan binari ini salah. Kancil juga tidak dimasukkan kerana ia aktif pada waktu fajar dan senja.

| Haiwan | Label | Status | Sumber |
|---|---|---|---|
| Sunda slow loris | NIGHT | v1 + snippet; SAFE | [Scholastic](https://scienceworld.scholastic.com/issues/2020-21/101920/cute-but-deadly.html); [Natural World Safaris, Danum](https://www.naturalworldsafaris.com/asia/borneo/danum-valley) |
| Western tarsier | NIGHT | snippet; SAFE-after-check | [Natural World Safaris, Danum](https://www.naturalworldsafaris.com/asia/borneo/danum-valley) |
| Sunda colugo | NIGHT | snippet; SAFE-after-check | [Culture Trip, Bako](https://theculturetrip.com/articles/a-guide-to-sarawaks-bako-national-park) |
| Sunda pangolin | NIGHT | snippet; SAFE-after-check | [Culture Trip, Bako](https://theculturetrip.com/articles/a-guide-to-sarawaks-bako-national-park) |
| Bornean orangutan | DAY | v1 (sarang setiap malam); SAFE | [WWF-UK](https://www.wwf.org.uk/sites/default/files/2018-01/WWF_WIW_2017_Factsheet_Orang-utan%20FINAL.pdf) |
| Siamang | DAY | v1, full page; SAFE | [PIN siamang](https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-siamang/) |
| White-handed gibbon | DAY | full page; SAFE | [PIN lar gibbon](https://primate.wisc.edu/primate-info-net/pin-factsheets/pin-factsheet-lar-gibbon/) |
| Flying dragon / Flying Lizard | DAY | v1 tip "sunny days"; SAFE-after-check | [National Geographic](https://www.nationalgeographic.com/animals/reptiles/facts/draco-lizard) |

Fakta bonus "huge eyes for seeing in the dark" untuk kongkang adalah v1 (Scholastic, full page). Ada satu amaran. Senarai Danum dan Bako menyebut "slow loris", tetapi kongkang di Borneo ialah spesies lain. Oleh itu halaman ini tidak boleh menyebut taman Borneo untuk kongkang Sunda. Culture Trip juga termasuk dalam URL yang tidak dapat dibuka dalam audit lepas, jadi tiga baris bertanda "after-check" memerlukan sumber kedua, contohnya halaman Sarawak Forestry atau Sabah Parks. Binaan: medalion daripada kotak potongan yang dipilih dengan tangan. Pengesahan: kunci daripada `ACT_FACTS`; label hanya dicetak jika status ialah SAFE. **Kunci p48:** dua senarai, DAY dan NIGHT.

### p40 Dot-to-Dot: Rajah Brooke's Birdwing, 1–30

Sambung titik ialah salah satu daripada empat format teras, dan ia juga dijual sebagai produk berasingan di Etsy ([Etsy 1576832698](https://www.etsy.com/listing/1576832698)). Tahap 1–30 (2 daun) mengikut progresi 1–10 → 1–25 → 1–50 yang digunakan buku sambung titik. Titik permulaan bertanda bintang. Garis dalaman (badan dan corak sayap) dicetak kelabu pudar supaya bentuk tidak menjadi gumpalan. Kapsyen: "Rajah Brooke's birdwing is Malaysia's national butterfly." (snippet) ([Malay Mail 2024](https://malaymail.com/news/life/2024/07/28/sabah-conserves-national-butterfly-rajah-brookes-birdwing-for-future-generations/145218)).

Kaedahnya dibina daripada prototaip. `approximate_polygon` gagal kerana titik berkumpul pada butiran. **Pensampelan panjang lengkok yang sama rata (40 titik) pada siluet terasing** memberi titik yang tersusun dan boleh dibaca, dan bentuk rama-rama kekal dikenali. Untuk haiwan berbulu seperti kubung dan tenggiling, hasilnya hanya gumpalan kabur, jadi kaedah ini dihadkan kepada rama-rama. Pengesahan: assert jarak minimum antara label nombor dan titik jiran (dicadangkan ≥ 4 mm selepas skala 0.94; ini peraturan reka bentuk, belum diuji cetak), dan titik 1 diletakkan secara manual di hujung sayap. **Syarat:** lukisan Rajah Brooke pernah dinilai "generic butterfly" tanpa sayap depan yang panjang dan tajam. Halaman ini hanya boleh dicetak jika lukisan 3.1 menunjukkan bentuk sebenar. Jika tidak, tukar kepada rama-rama atlas dan gantikan p41 dengan salinan grid kubung (lihat Bahagian idea yang ditolak). **Kunci p48:** lakaran kecil bentuk yang sudah siap.

### p41 Draw the Other Half: Atlas Moth

Separuh kiri rama-rama atlas terasing berada di sebelah grid 8 lajur kelabu pudar. Separuh kanan ialah grid kosong yang sama. Kanak-kanak 6–8 tahun menyalin petak demi petak, manakala kanak-kanak yang lebih tua boleh mengabaikan grid. Daripada 30 lukisan, hanya rama-rama atlas dan Rajah Brooke yang benar-benar simetri. Skor IoU cermin untuk rama-rama atlas ialah 0.55, Rajah Brooke 0.40, dan semua haiwan lain ≤ 0.14. Kemahiran: simetri dan penaakulan ruang. Kemahiran ruang dan matematik sudah berkait sejak umur 3 ([Verdine et al. 2014](https://pmc.ncbi.nlm.nih.gov/articles/PMC3962809)), tetapi Newcombe mengingatkan bahawa teka-teki bentuk sahaja "not enough" tanpa interaksi aktif ([BPS Psychologist](https://www.bps.org.uk/psychologist/building-spatial-skills-preschool)). Pek "draw the other half" haiwan memang lazim dijual di TES ([TES 13307907](https://www.tes.com/teaching-resource/animals-draw-the-other-half-13307907)).

Fakta: "one of the biggest moths in the world" (v1) ([NHM](https://www.nhm.ac.uk/discover/spotlight-the-atlas-moth.html)). Kapsyen pilihan ialah versi yang sudah dibetulkan, "A grown-up atlas moth has no working mouth. It lives for only one or two weeks." (snippet) ([Wikipedia](https://en.wikipedia.org/wiki/Attacus_atlas)). Binaan: potong lukisan terasing pada pusat kotak sempadan. Pengesahan: get IoU ≥ 0.4, dan semak bahawa tiada sisa daun pada separuh yang dipotong. **Kunci p48:** tiada jawapan tunggal, hanya nota "Compare with the moth on page 27".

### p42 Rainforest Layers: Who Lives Where?

Empat jalur vektor mengisi halaman: "High in the trees (canopy)", "Low down (understorey)", "Forest floor" dan "River". Jalur dilukis dengan garis sahaja, tanpa isi warna, supaya jimat dakwat. Lapan medalion diletakkan di tepi halaman, dan kanak-kanak melukis garis dari setiap medalion ke jalurnya. Bonus 3 daun: "Some animals use two layers! Draw two lines for the sun bear." Format isihan lapisan dan habitat ini dijual oleh kedai besar dalam carian hutan hujan Etsy ([Etsy 1001428124](https://www.etsy.com/listing/1001428124/rainforest-animals-layers-activity); [Etsy 1624409825](https://www.etsy.com/listing/1624409825/animal-habitats-animal-sorting-activity)). Kemahiran: habitat dan lapisan. Topik ini sepadan dengan NGSS 2-LS4-1 dan KS1 Tahun 2 "habitats", dan secara inferens dengan KSSR. Model lapisan mengikut [IFAW](https://www.ifaw.org/journal/animals-layers-forest).

Lapisan emergent digugurkan kerana tiada sumber yang mengesahkan haiwan tertentu di lapisan itu. Pokok "lolipop" lama diganti dengan jalur.

| Haiwan | Jalur | Status | Sumber |
|---|---|---|---|
| Bornean orangutan | Canopy | v1; SAFE | [WWF-UK](https://www.wwf.org.uk/sites/default/files/2018-01/WWF_WIW_2017_Factsheet_Orang-utan%20FINAL.pdf) |
| White-handed gibbon | Canopy | v1; SAFE | [Smithsonian](https://nationalzoo.si.edu/node/6822) |
| Blue-crowned hanging parrot | Canopy | v1; SAFE | [NParks](https://www.nparks.gov.sg/florafaunaweb/fauna/2/6/268) |
| Sunda colugo | Canopy | v1; SAFE | [NHM](https://www.nhm.ac.uk/discover/colugos-expert-gliders-of-the-forest.html) |
| Western tarsier | Understorey (low down) | v1 + snippet; SAFE | [NEPC](https://neprimateconservancy.org/horsfields-tarsier/); [ADW Tarsiidae](https://animaldiversity.org/accounts/Tarsiidae) |
| Gaur | Forest floor | v1, full page; SAFE | [Ecology Asia](https://www.ecologyasia.com/verts/mammals/gaur.htm) |
| Malayan tapir | Forest floor **dan** river (kedua-duanya betul) | v1, snippet; SAFE | [Louisville Zoo](https://louisvillezoo.org/animalsandplants/malayan-tapir/) |
| Asian water monitor | River | v1; SAFE-after-check (URL Columbus Zoo tidak dibuka dalam audit lepas) | [Columbus Zoo](https://columbuszoo.org/animals/common-water-monitor) |
| Sun bear (bonus) | Forest floor **dan** trees | snippet; SAFE-after-check | [Sarawak Forestry](https://forestry.sarawak.gov.my/web/subpage/webpage_view/873) |

Lapisan kera hantu ("low down") selaras dengan fakta p17 yang sudah dibetulkan, iaitu ia melompat antara batang rendah dekat lantai hutan. Pengesahan: kunci membenarkan lebih daripada satu jawapan bagi tapir dan beruang madu. Assert memastikan setiap baris ada URL. **Kunci p48:** senarai jalur dengan tanda "✓✓" bagi haiwan dua lapisan.

### p43 Word Search: grid dalam margin, perkataan melintang dan menurun

Grid 12 × 12 dihadkan kepada lajur 184 mm. Ini membetulkan pepijat lama di mana grid melimpah hingga ke tepi kertas. Sepuluh perkataan Inggeris ditempatkan dengan kuota tepat, 5 melintang dan 5 menurun (2 daun). Perkataan dipilih daripada haiwan dalam bahagian ini: TAPIR, TIGER, HORNBILL, PANGOLIN, COLUGO, TARSIER, GIBBON, SIAMANG, PYTHON, ORANGUTAN. Dua perkataan Melayu bonus ditempatkan secara pepenjuru (3 daun): **KANCIL** dan **GAJAH**. Kedua-duanya antara nama Melayu yang selamat atau disahkan (snippet untuk Kancil) ([Wikipedia IPFS](https://en.wikipedia-on-ipfs.org/wiki/Lesser_mouse-deer)). Tahap ini mengikut konvensyen vendor: melintang/menurun untuk K–2, dan pepenjuru untuk 8–9 tahun ([kdpeasy](https://www.kdpeasy.com/blog/word-search-puzzle-difficulty-levels)). Sumber ini lemah. Bentuk huruf ialah Andika Bold, huruf besar.

Fakta: tiada, kecuali ejaan nama. Binaan: gunakan semula `make_grid()`/`grid_svg()` (`EP:308–346`) dengan parameter kuota arah. Pengesahan: semakan lapan arah sedia ada, iaitu setiap perkataan muncul tepat sekali, ditambah assert kuota arah dan lebar grid ≤ 184 mm. **Kunci p48:** grid yang diselesaikan (`grid_svg(solved=True)`).

### p44 Maze 2: Dad Hornbill brings figs to the nest

Maze sukar (3 daun), 12 × 12 sel dengan banyak jalan mati. Cerita: "Mum hornbill stays sealed inside a tree hole with her eggs. Help Dad bring figs to the small slit!" Kemahiran: perancangan dan visual-motor. Maze yang lebih padat untuk umur 8–10 ialah inferens daripada norma motor halus, bukan piawai bersumber. Fakta: sarang yang ditutup dan bapa menyuap melalui celah (snippet; ayat sudah dibetulkan oleh audit lepas kerana sumber menyebut pasangan itu menutup lubang bersama) ([World Land Trust](https://www.worldlandtrust.org/species/rhinoceros-hornbill/); [BirdLife](https://datazone.birdlife.org/species/factsheet/rhinoceros-hornbill-buceros-rhinoceros/text)), serta enggang makan buah ara (v1). Status: SAFE.

Binaan: penjana yang sama seperti p37 dengan grid lebih besar. Pokok dan lubang sarang dilukis sebagai vektor (batang, lubang, celah). Enggang menggunakan ikon terasing jika prototaip berjaya. Jika tidak, medalion kepala digunakan kerana casque mudah dikenali. Pengesahan: BFS penyelesaian tunggal, dan lebar laluan ≥ 7 mm selepas skala. **Kunci p48:** maze kecil dengan laluan penyelesaian.

### p45 Record Breakers of Malaysia: pilih juara daripada tiga

Lapan kad. Setiap kad mengandungi satu ayat juara dan tiga medalion, dan kanak-kanak membulatkan juaranya. Halaman ini menggantikan kuiz bertulis lama: masih ada bacaan untuk umur 8–10, tetapi tidak perlu menulis jawapan. Tiada nombor berat atau panjang digunakan, kerana kebanyakan nombor tidak dapat disahkan. Hanya superlatif yang bersumber digunakan.

| Kad (teks halaman) | Juara | Status | Sumber |
|---|---|---|---|
| The longest snake in the world | Reticulated python | v1; SAFE | [Guinness](https://www.guinnessworldrecords.com/world-records/70275-longest-snake) |
| The biggest wild cattle in the world | Gaur | full page; SAFE | [Wikipedia](https://en.wikipedia.org/wiki/Gaur) |
| The smallest bear in the world | Sun bear | v1; SAFE | [NatGeo Kids](https://kids.nationalgeographic.com/animals/mammals/sun-bear) |
| The biggest gibbon | Siamang | v1, full page; SAFE | [Smithsonian](https://nationalzoo.si.edu/node/6822) |
| One of the smallest hoofed animals | Lesser mouse-deer | snippet; SAFE-after-check | [Guinness](https://www.guinnessworldrecords.com/world-records/83199-smallest-ungulate) |
| The second-heaviest lizard in the world | Asian water monitor | v1 + snippet; SAFE | [UF crocdoc](https://crocdoc.ifas.ufl.edu/publications/articles/Briggs-Gonzalez%20et%20al%202022%20Asian%20water%20monitor%20bioprofile.pdf) |
| One of the biggest moths in the world | Atlas moth | v1; SAFE | [NHM](https://www.nhm.ac.uk/discover/spotlight-the-atlas-moth.html) |
| In Borneo live the smallest elephants in Asia | Asian elephant | snippet; SAFE-after-check | [IUCN 2024](https://www.iucn.org/press-release/202406/bornean-elephant-endangered-iucn-red-list) |

Pilihan pengalih dipilih supaya masuk akal tetapi jelas salah. Contohnya, kad "smallest bear" menawarkan beruang madu, gajah dan kancil. Ayat biawak air mesti "second-heaviest", bukan "second-biggest", supaya selaras dengan pembetulan p30. Binaan: grid 2 × 4 kad. Pengesahan: setiap kad mesti mempunyai tepat satu medalion yang sepadan dengan `champion` dalam `ACT_FACTS`, dan pengalih tidak boleh juga memenuhi superlatif itu. **Kunci p48:** nama juara bagi setiap kad, dengan nombor halaman haiwan (`PAGE_OF`) supaya kanak-kanak boleh membaca lanjut.

### p46 Rainforest Passport dan p47 Certificate: ganjaran dikekalkan, misi dicantumkan

Pasport 30 cop dipindahkan tanpa perubahan dari p44 ke p46, kecuali nama yang dikemas kini (contohnya "Flying Lizard" jika diterima). Pasport dikekalkan kerana murah, dirujuk oleh p3, dan ganjaran ialah nilai tambah yang lazim dalam penyenaraian yang laku. Penyenaraian yang paling kerap menyebut kunci jawapan, sijil dan saiz A4 + Letter ([Etsy 4633883660](https://www.etsy.com/listing/4633883660); [Etsy 4337393966](https://www.etsy.com/listing/4337393966/animal-head-matching-printable-toddler)).

Sijil berpindah dari p46 ke p47. Halaman misi (p45 lama, teks sahaja) dicantumkan ke dalam sijil sebagai **penjejak 11 daun**, satu daun untuk setiap halaman aktiviti p35–p45 yang siap diwarna. Sijil juga membawa tiga ikrar pemuliharaan yang sudah bersumber dalam v1: "Never buy anything made from wild animals", "Never feed wild animals or monkeys" dan "Watch quietly from far away". Kenyataan sijil diubah menjadi "has met all 30 rainforest animals and finished the Ranger Trail". Gambar penjuru menggunakan versi terasing atau medalion supaya tidak lagi berlanggar dengan label tandatangan, dan tajuk SVG menggunakan `'Baloo 2'` bertanda petik. Tiada kunci diperlukan untuk kedua-dua halaman ini.

### p48 Answer Key: dijana, bukan disusun dengan tangan

Sepuluh panel dalam grid 3 lajur × 4 baris, kira-kira 60 × 65 mm setiap satu. Panel itu ialah p35, p36, p37 (maze kecil), p38, p39, p40 (lakaran kecil), p42, p43 (grid diselesaikan), p44 (maze kecil) dan p45. p41 hanya mendapat satu baris nota. Tajuk panel dijana daripada nombor halaman sebenar setiap aktiviti, jadi rujukan seperti "page 161 but the last page is 158" yang dikritik dalam ulasan buku aktiviti tidak boleh berlaku ([desertcart, ulasan ArgoPrep](https://www.desertcart.lk/products/310408150-kids-summer-academy-by-argoprep-prek-to-k-8-weeks)). Setiap aktiviti memulangkan `(html, key)` seperti `match_page()`, dan `p48()` melukis kunci itu dalam satu gelung. Kunci berada dalam PDF yang sama dan tidak memerlukan QR. Ketiadaan kunci, dan kunci di sebalik QR, ialah aduan yang didokumenkan ([desertcart, 365 Jumbo](https://www.desertcart.lk/products/100005790-365-jumbo-activity-book-for-kids-ages-4-8-over)).

## Lima halaman lain mesti berubah serentak

Kebergantungan berikut dikodkan keras dalam `extra_pages.py` dan `build_book.py`. Kesemuanya mesti dikemas kini dalam komit yang sama, supaya tiada halaman yang menunjuk ke kandungan lama.

| Halaman / fail | Sekarang | Perubahan |
|---|---|---|
| p3 langkah 6 (`EP:95`) | "Stamp your Rainforest Passport on page 44…" | "…on page 46…" |
| p3 kotak dewasa (`EP:102`) | "Pages 35–47 are activities, with answers on page 48." | "Pages 35–45 are activities. Look for the leaves: 1 leaf = ages 4–6, 2 leaves = ages 6–8, 3 leaves = ages 8–10. Passport p46, certificate p47, answers p48." Tambah satu baris: "On food pages, → means 'is food for'." |
| p45 lama (`MISSION`, `EP:422–425`) | 10 misi teks; misi 10 "Complete your Rainforest Passport" | Halaman dibuang; tiga ikrar dan penjejak 11 daun pindah ke sijil p47 |
| p46 lama → p47 (`EP:436–454`) | "has met all 30 rainforest animals" | "…and finished the Ranger Trail"; betulkan pertindihan gambar penjuru dan fon |
| p50 kad "What's inside?" (`EP:534–536`) | "Puzzles & food chains: Footprints, word search, counting, quiz" · "Passport & missions: Stamp 30 animals, finish 10 ranger missions" · "Certificate…" | "Puzzles: Mazes, dot-to-dot, word search, count & I-spy" · "Science sorts: Who eats what, day or night, forest layers, record breakers" · "Passport & certificate: Stamp 30 animals, become a Junior Rainforest Ranger" (tambah "Answer key included" pada baris produk) |
| p49 glosari (`EP:502–506`) | Ada Canopy, Nocturnal | Pilihan: tambah "Understorey" dan "Food chain". Senarai sumber mesti menambah sumber baharu yang digunakan hanya oleh aktiviti (Danum/Bako bagi siang/malam, IUCN 2024 bagi gajah Borneo) |
| `build()` (`EP:558–562`) | Memulangkan kunci p2–4, p35–50; `p48(key35, key40)` | Kekalkan kunci 35–50 (assert 50 halaman dalam `build_book.py` baris 21); `p48(keys)` menerima kamus semua kunci |
| Kod mati | `HIDDEN`, `hidden_scene()` (`EP:230–263`), `FEET`, `foot_svg()`, `COLOUR6`, `COUNTS`, `CHAINS`, `M40`, `WHERE41`, `QUIZ` | Buang |
| Penyenaraian Etsy | – | Namakan format dalam tajuk ("Mazes, Dot-to-Dot, Word Search, I Spy, Answer Key, Certificate") dan nyatakan dengan jelas "black-and-white line art for home printing" |

Baris terakhir bukan halaman buku, tetapi ia penting. Penjual yang mengenakan harga lebih tinggi menamakan bahan tambahan dalam tajuk penyenaraian ([Etsy 4479496333](https://www.etsy.com/listing/4479496333/rainforest-animals-worksheets-toucan)). Pembeli juga pernah mengadu kerana penyenaraian tidak menyebut bahawa buku itu hitam-putih ([desertcart, 365 Jumbo](https://www.desertcart.lk/products/100005790-365-jumbo-activity-book-for-kids-ages-4-8-over)). Ada satu kaveat tentang bukti Etsy. Bilangan ulasan pada kad carian Etsy ialah bilangan ulasan kedai, bukan penyenaraian, jadi ia hanya petanda saiz penjual.

## Lapan perkara mesti disemak sebelum fail dicetak

Bahagian ini sengaja tidak menggunakan fakta yang paling lemah. Namun beberapa fakta yang digunakan masih bergantung pada snippet sahaja, kerana Wikipedia, ADW, Ecology Asia, Sarawak Forestry dan PRPM tidak dapat dibuka dalam sesi kajian. Senarai di bawah ialah pintu cetak (print gate). Medan `status` dalam `ACT_FACTS` hanya boleh ditukar kepada SAFE selepas halaman sumber dibaca penuh.

| # | Perkara | Halaman | Tindakan |
|---|---|---|---|
| 1 | Kera hantu, kubung dan tenggiling sebagai NIGHT (senarai lawatan malam Danum/Bako, snippet; Culture Trip tidak dapat dibuka) | p39 | Cari sumber kedua (Sarawak Forestry, Sabah Parks, ADW) |
| 2 | Cicak terbang sebagai DAY (tip v1 "sunny days") | p39 | Sahkan pada halaman National Geographic atau NParks |
| 3 | Biawak air di sungai; beruang madu di tanah dan pokok | p42 | Buka Columbus Zoo atau ganti; buka Sarawak Forestry |
| 4 | Keluang makan buah dan madu bunga (ADW disekat) | p38 | Buka ADW atau SeaWorld |
| 5 | Kancil "one of the smallest hoofed animals"; gajah Borneo "smallest in Asia"; biawak air "second-heaviest" | p45 | Baca halaman Guinness, IUCN 2024 dan sumber biawak dengan penuh |
| 6 | Rajah Brooke sebagai rama-rama kebangsaan (Malay Mail, snippet); ejaan KANCIL dan GAJAH | p40, p43 | Semak artikel penuh; semak PRPM bagi ejaan |
| 7 | Bentuk lukisan Rajah Brooke (sayap depan tajam) dan keputusan pengasingan enggang serta keluang | p35, p36, p40, p44 | Semak lembaran kenalan selepas langkah `ISOLATE`; guna pelan sandaran jika gagal |
| 8 | Saiz cetakan: label titik, lebar laluan maze dan kelabu bayang selepas skala Letter 0.94 | p35, p37, p40, p44 | Cetak satu halaman A4 dan satu halaman Letter pada pencetak rumah dan ukur dengan pembaris |

Fakta yang sudah **full page** atau v1 yang disemak (siamang, ungka, seladang, kongkang, tenggiling, enggang, tapir, rama-rama atlas, ular sawa) tidak memerlukan pusingan tambahan. Namun ia perlu disemak semula jika ayat pada halaman haiwan diubah lagi.

## Lima belas idea ditolak kerana seni, fakta atau ruang

| Idea | Sebab ditolak |
|---|---|
| Cari beza (spot the difference) | Memerlukan adegan tersusun dan suntingan seni manual; dinilai "medium–hard"; ulasan buku sejenis mengadu ia "too easy" untuk kanak-kanak lebih tua ([Goodreads](https://www.goodreads.com/book/show/42478839-spot-the-differences)) |
| Sambung titik automatik untuk haiwan berbulu | Prototaip menghasilkan gumpalan kabur untuk kubung dan tenggiling; dihadkan kepada rama-rama |
| Tapak kaki (p35 lama) | Ikon kasar; tapak kaki enggang bukan tanda sebenar; hanya tapak tiga jari tapir yang bersumber (snippet); tiada sumber untuk tapak harimau atau harimau kumbang |
| Rantai pemangsa yang berakhir dengan salah satu daripada 30 haiwan dimakan (harimau → beruang madu, ular sawa → kancil, kongkang → harimau dahan) | Sama ada tidak disahkan atau menyedihkan untuk kanak-kanak kecil. Rantai kongkang → harimau dahan bersumber (Smithsonian, full page) tetapi tetap ditolak atas sebab kesesuaian umur |
| Kancil → harimau | p21 sendiri mengajar bahawa kancil "not a true deer"; tiada sumber |
| Jaring makanan (food web) | KSSR meletakkannya di Tahun 5 (kira-kira umur 11), di luar julat buku ([salinan RPT Tahun 5](https://docs.google.com/document/d/1pv5_mRC34oEX54X1QBOLaRfoZnWTZC-b/export?format=pdf)); kanak-kanak kecil hanya memahami pautan satu langkah ([Grotzer et al.](https://clic.gse.harvard.edu/file_url/188)) |
| Kitar hidup | Memerlukan lukisan telur, berudu dan anak yang tidak wujud |
| Susunan saiz dengan nombor | Berat dan panjang kebanyakan haiwan tidak disahkan; diganti superlatif bersumber di p45 |
| Kad potong, bingo, kad imbas, permainan papan | Memotong halaman merosakkan buku 50 halaman, dan permainan papan tiada kunci. Sesuai sebagai **fail bonus berasingan** (Etsy membenarkan sehingga 5 fail) |
| Silang kata bergambar | Usaha sederhana dan bertindih dengan carian perkataan; simpanan untuk edisi akan datang |
| Peta "Where could you see me?" (taman negara) | Senarai taman datang daripada sumber pelancongan (snippet); kongkang Sunda tidak boleh dipetakan ke taman Borneo |
| Nombor talian aduan hidupan liar | Nombor PERHILITAN, Jabatan Hidupan Liar Sabah dan SFC hanya dilihat melalui senarai MYCAT, dan talian MYCAT sendiri sudah tidak aktif ([MYCAT](https://mycat.my/inquiries-1)) |
| Padanan nama Melayu (p40 lama) | Hanya kira-kira lapan nama yang selamat atau disahkan; dua daripadanya dipindah ke bonus carian perkataan |
| Where Do I Live (p41 lama), Favourite Animal (p42 lama), Colour Challenge (p36 lama), kuiz bertulis (p47 lama) | Mengulang peta halaman haiwan, mengulang p2, mengulang halaman mewarna (dengan lukisan katak yang salah), dan beban menulis terlalu tinggi untuk umur 4–6 |
| "Who flies or glides?" (kubung, keluang, cicak terbang, katak terbang, enggang, Rajah Brooke) | Kesemuanya bersumber v1 dan idea ini kuat, tetapi ia memerlukan lukisan katak yang salah. **Simpanan pertama** jika katak dijana semula, sebagai ganti p45 atau sebagai fail bonus |

Salinan grid kubung (copy-the-grid) tidak ditolak atas sebab kualiti. Ia mudah dibina dan disokong prototaip, tetapi ruang tidak mencukupi. Ia menjadi **pelan sandaran p41** jika lukisan Rajah Brooke gagal semakan dan rama-rama atlas perlu berpindah ke p40.

## Kesimpulan

Kekangan "tiada seni baharu" rupa-rupanya tidak menyempitkan pilihan aktiviti. Yang lebih menentukan ialah **status fakta**. Hampir setiap format yang laku boleh dijana daripada lukisan sedia ada sebaik sahaja langkah pengasingan dan medalion wujud. Penapis sebenar ialah soalan mudah: adakah setiap jawapan dalam kunci disokong sumber yang boleh dibuka? Itulah sebabnya isihan siang/malam dan lapisan hanya menggunakan lapan haiwan setiap satu, bukan 30, dan sebab rantai makanan berhenti di tumbuhan dan serangga. Bahagian aktiviti lama ialah senarai halaman. Bahagian baharu ini ialah sistem: satu jadual fakta bersama status, penjana bersama assert, dan kunci yang dijana. Ini menjadikan Edisi 3.2 dan seterusnya lebih murah untuk dibaiki daripada Edisi 3.1.

Implikasi komersialnya juga berbeza daripada jangkaan. Lencana Bestseller dalam carian Etsy diberikan kepada himpunan mewarna yang murah, bukan buku aktiviti. Jadi halaman aktiviti tidak akan menjual buku ini sendirian. Fungsinya ialah membezakan buku dan membenarkan harga yang lebih tinggi. Kedai yang meletakkan harga $5–10 membingkai produk mereka sebagai "science", "homeschool" atau "fact" ([Etsy 4480968413](https://www.etsy.com/listing/4480968413/rainforest-nature-study-workbook-for)). Tiga isihan sains bersumber Malaysia (makanan, siang/malam, lapisan) ditambah halaman juara rekod ialah bahagian yang paling jarang ada pada pesaing. Bahagian itu patut ditonjolkan dalam foto penyenaraian dan kad p50, dengan syarat lapan semakan di atas diselesaikan dahulu.
