# Laporan Semakan Fakta Botani (Bahagian B, C)

- **Tarikh semakan:** 9 Disember 2026
- **Kaedah:** Halaman Kew POWO dibaca melalui Firecrawl, kerana rangkaian sesi ini menyekat POWO secara terus.
- **Sumber lain:** dibaca melalui carian web. Hanya sumber yang benar-benar dibaca disenaraikan di bawah.
- **Fail data:** `data/editorial_v2.py`, satu-satunya tempat semua pembetulan disimpan. Data Draf v1 (`data/fruits.py`, commit `3575374`) tidak diubah.

**Piawai geografi.** Buku ini menggunakan satu piawai sahaja: julat asli (native range) Kew POWO.
- **NATIVE:** POWO menyenaraikan Malaya (Semenanjung Malaysia) atau Borneo sebagai julat asli.
- **TRAVELLER:** selain daripada itu.

## 1. Keputusan Kew POWO (dibaca 9 Dis 2026)

| Buah | Nama diterima POWO | Julat asli (POWO) | Lencana |
|---|---|---|---|
| Durian | *Durio zibethinus* | Borneo, Sumatera. Di Malaya ia diperkenalkan. | NATIVE (melalui Borneo: Sabah, Sarawak) |
| Manggis | *Garcinia mangostana* | Semenanjung Malaysia, Borneo | NATIVE |
| Langsat / Duku | ***Epicharis parasitica*** (*Lansium parasiticum* ialah sinonim) | Taiwan hingga Malesia dan Queensland, termasuk Malaya dan Borneo | NATIVE |
| Cempedak | *Artocarpus integer* | Termasuk Malaya dan Borneo | NATIVE |
| Jambu air | *Syzygium samarangense* | NE India hingga N. Vanuatu, termasuk Malaya dan Borneo | NATIVE |
| Sentul | *Sandoricum koetjape* | Malesia hingga New Guinea | NATIVE |
| Dabai | *Canarium odontophyllum* | Sumatera, Borneo, Palawan | NATIVE |
| Bambangan | *Mangifera pajang* | Borneo | NATIVE |
| **Kelapa** | *Cocos nucifera* | Maluku, Filipina, New Guinea hingga Pasifik. **Malaya dan Borneo disenaraikan sebagai "introduced".** | TRAVELLER (kekal) |
| Kuini | *Mangifera odorata* | Indo-China | TRAVELLER |
| Limau bali | *Citrus maxima* | Assam hingga Indo-China | TRAVELLER |
| Belimbing | *Averrhoa carambola* | Jawa Tengah dan Timur hingga Maluku | TRAVELLER |

Status buah lain (rambutan, pulasan, mata kucing, tarap dan semua buah dari benua Amerika) disahkan dengan POWO pada peringkat penyelidikan. Lihat `research_notes/`.

**Percanggahan yang diselesaikan:**
- **Kelapa:** lencana TRAVELLER memang betul ikut POWO. Fakta lama ("Indo-Malayan region") yang bercanggah. Ia diganti dengan julat POWO.
- **Langsat dan duku:** POWO kini menerima *Epicharis parasitica* (Mabberley, 2021). Buku ikut POWO, dan nama lama disebut dalam nota tatanama di m/s 49.

## 2. Pembetulan untuk 30 buah

| m/s | Buah | Perubahan | Sumber |
|---|---|---|---|
| 5 | Durian | Fakta "falls by itself" dibuang kerana terlalu mutlak. Heritage Fact baharu: tempoyak. | ScienceDirect (Rajagukguk et al., 2021) |
| 6 | Rambutan | Fakta "rambut" diberi label Heritage. | Morton |
| 7 | Manggis | Fakta Kemaman dilembutkan kepada "Some botanists think…". | Morton |
| 8–9 | Langsat, Duku | Nama saintifik ditukar kepada *Epicharis parasitica*. | POWO |
| 10 | Cempedak | Fakta baharu: buah tumbuh pada batang. Heritage: cempedak goreng. | growables.org (Morton); blog resipi |
| 12 | Pisang | Asal: "New Guinea and Southeast Asia, about 7,000 years ago". Fakta baharu: batang palsu (pseudostem) dibentuk oleh daun. | ProMusa |
| 14 | Nanas | Tahun 1985 dibuang (1985 ialah tahun program kacukan bermula; Josapine dilancar 1996). "Caribbean welcome" diganti dengan fakta mahkota dan tunas. | ITFNet; Morton |
| 15 | Mangga | "National fruit" (sumber Wikipedia sahaja) diganti dengan "grown in India for more than 4,000 years". | PMC3249901 |
| 16 | Jambu batu | Fakta baharu: burung menyebarkan biji. | CRFG (growables.org) |
| 17 | Belimbing | "All year round" diganti dengan dua jenis, masam dan manis. Nota buah pinggang kini bersumber. | Morton; PMC7735120 |
| 18 | Buah naga | "Came to Malaysia in 1999" dibuang kerana tidak dapat disahkan. Fakta baharu: bunga mekar pada waktu malam. | Oxford Botanic Garden |
| 19 | Tembikai | Fakta baharu: kira-kira 92% air. | National Watermelon Promotion Board |
| 20 | Kelapa | Status dan fakta 1 kini ikut POWO. Fakta baharu: kelapa boleh terapung merentasi laut. | POWO; Britannica |
| 23 | Jambu air | Fakta 1 disahkan pada spesies yang betul. Fakta baharu: sepupu jambu batu (famili Myrtaceae). | POWO |
| 27 | Dabai | Fakta baharu: julat POWO dan isi biji yang boleh dimakan. Heritage: direndam air suam. | POWO; ResearchGate; PMC9572975 |
| 28 | Tarap | Fakta NSF diberi label Heritage. | NSF |
| 29 | Bambangan | Fakta baharu: buah terbesar dalam genus mangga (0.5–1 kg). Heritage: nonsom. | ScienceDirect Topics; Borneo Post |
| 31 | Kedondong | Fakta baharu: gugur ketika hijau, kemudian masak menjadi keemasan. Heritage: dimakan hijau dengan cecah. | Morton; Specialty Produce |
| 33 | Markisa | Fakta Cameron Highlands diberi sumber. | gobowtie.com (blog) |
| 34 | Nona | Fakta baharu: ulas mudah terpisah apabila masak. | growables.org |

**Medan baharu di setiap halaman buah:**
- **Family:** nama famili dalam bahasa Latin dan Inggeris.
- **Grows on:** cara tumbuhan itu tumbuh (pokok, palma, pokok menjalar, kaktus atau herba gergasi).
- **First grew wild in:** julat asli ikut POWO, dipermudahkan untuk kanak-kanak.

**Malaysian Heritage Facts (10 buah):** durian, rambutan, cempedak, nanas, jambu air, mata kucing, dabai, tarap, bambangan, kedondong. Ayatnya menggunakan "some" atau "many people", tidak pernah "semua orang Malaysia".

## 3. Sumber yang lemah (untuk keputusan anda)

| Fakta | Sumber | Kenapa lemah |
|---|---|---|
| Cempedak goreng | Blog resipi (seasaltwithfood.com) | Amalan ini memang terkenal, tetapi tiada sumber akademik. |
| Cameron Highlands (markisa) | Blog (gobowtie.com) | Sumber asal ialah PROSEA, yang disekat oleh rangkaian. |
| Bunga buah naga waktu malam | Kiriman Facebook Oxford Botanic Garden | Institusi yang dipercayai, tetapi formatnya kiriman media sosial. |
| Kedondong dengan cecah | specialtyproduce.com | Laman komersial. |
| Isi biji dabai | ResearchGate (kajian pembangunan produk) | Bukan jurnal utama. |

## 4. Perkara yang masih terbuka

- **Warna Real Colours** belum disahkan satu demi satu. Kini ia dinyatakan sebagai cadangan, dengan ayat "Real fruits vary" di m/s 3 dan 49.
- **Langsat dan duku** dalam lukisan menunjukkan 4 ruang, sedangkan buah sebenar biasanya ada 5–6. Teks halaman tidak menyebut bilangan ruang.
