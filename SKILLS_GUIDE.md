# Panduan Claude Skills

Rujukan semua skill yang aktif dalam Claude Code untuk projek ini. Dikemas kini 3 Disember 2026.

## Ringkasan

| Kumpulan | Bilangan | Lokasi |
|---|---|---|
| Skill projek | 58 | `.claude/skills/` dalam repo ini (kekal, ikut repo) |
| Skill global | 2 | `~/.claude/skills/` (graphify, session-start-hook) |
| Skill terbina Claude Code | 15 | Sedia ada |
| Skill plugin Anthropic | 14 | Sedia ada, nama bermula `anthropic-skills:` |
| **Jumlah** | **89** | |

### Dua cara guna

- **Automatik.** Kebanyakan skill aktif sendiri apabila permintaan anda sepadan dengan tujuannya. Contoh: "humanize teks ini" memuatkan `humanizer`.
- **Arahan (⌨️).** Skill bertanda ⌨️ hanya berjalan apabila anda menaip arahannya, contohnya `/grill-me`.

Sumber, versi dan lesen setiap skill ada dalam `.claude/SKILLS_MANIFEST.md`.

## A. Perancangan dan pemikiran (15)

| Skill | Kelebihan | Cara guna |
|---|---|---|
| ⌨️ grill-me | Menyoal pelan anda bertubi-tubi sehingga semua kelemahannya terbongkar | `/grill-me` + pelan anda |
| ⌨️ grill-with-docs | Seperti grill-me, dan turut menulis dokumen keputusan (ADR) serta glosari | `/grill-with-docs` |
| ⌨️ to-spec | Menukar perbualan semasa menjadi spesifikasi dalam issue tracker | `/to-spec` |
| ⌨️ to-tickets | Memecah pelan kepada tiket kecil yang menyatakan susunan kebergantungan | `/to-tickets` |
| ⌨️ setup-matt-pocock-skills | Menetapkan tempat simpan tiket: GitHub, GitLab atau fail tempatan | Jalankan sekali sebelum `/to-spec` atau `/to-tickets` |
| ⌨️ handoff | Meringkaskan sesi supaya kerja boleh diteruskan dalam sesi baharu | `/handoff` + tujuan sesi seterusnya |
| ⌨️ teach | Mengajar konsep baharu langkah demi langkah | `/teach` + topik |
| ⌨️ to-questionnaire | Menukar keputusan yang belum jelas menjadi soal selidik untuk orang lain isi | `/to-questionnaire` |
| ⌨️ wait-what | Meminta Claude menerangkan semula jawapan yang mengelirukan | `/wait-what` |
| brainstorming | Menghalusi idea melalui soal jawab sebelum mula membina | "Saya nak buat produk baharu…" |
| writing-plans | Menulis pelan pelaksanaan berperingkat | "Buat pelan untuk…" |
| executing-plans | Melaksanakan pelan satu tugas pada satu masa, dengan semakan | "Laksanakan pelan ini" |
| subagent-driven-development | Mengagihkan tugas pelan kepada sub-agen supaya lebih pantas | Digunakan bersama writing-plans |
| using-git-worktrees | Mengasingkan kerja dalam worktree supaya kod utama selamat | Automatik semasa kerja kod |
| find-skills | Mencari dan memasang skill baharu | `/find-skills` + keperluan |

## B. Penulisan dan pemasaran (6)

| Skill | Kelebihan | Cara guna |
|---|---|---|
| humanizer | Membuang ciri tulisan AI daripada teks | "Humanize teks ini: …" |
| fact-checker | Menyemak fakta dengan sumber web rasmi dan mencadangkan pembetulan | "Semak fakta dokumen ini" |
| prompt-master | Menulis prompt yang dioptimumkan untuk Midjourney, Gemini, ChatGPT dan lain-lain | "Tulis prompt Midjourney untuk…" |
| hook-generator | Menjana 6 variasi ayat pembuka (hook) untuk satu topik | "Beri hook untuk post tentang…" |
| voice-builder | Membina profil gaya tulisan anda (about-me.md dan voice.md) | "Build my voice" + 3–5 contoh tulisan |
| post-writer | Menulis post mengikut gaya tulisan anda | "Tulis post tentang…" |

## C. Media sosial dan kandungan (7)

| Skill | Kelebihan | Cara guna |
|---|---|---|
| post-formatter | Menyusun post ikut kerangka PAS, AIDA, BAB, STAR atau SLAY | "Format sebagai PAS" |
| post-scorer | Memberi skor draf post berdasarkan prestasi post lama | "Score my post" (perlu token Apify) |
| content-matrix | Menjana 24–40 idea kandungan dalam satu jadual | "Beri idea post untuk sebulan" |
| niche-research | Mengumpul 20 berita terkini dalam niche anda | "Research my niche: printables" |
| profile-optimizer | Menulis semula profil: headline, about, banner | "Optimize my profile" |
| pinned-comment | Menulis komen pin berserta prompt gambar | "Tulis pinned comment" |
| newsletter-voice | Menyediakan panduan gaya untuk newsletter | Jalankan selepas voice-builder |

Nota: skill dalam kumpulan C dan D ditulis untuk LinkedIn dan Instagram. Claude boleh menyesuaikannya untuk Etsy dan Pinterest jika diminta.

## D. Visual, video dan data (7)

| Skill | Kelebihan | Cara guna |
|---|---|---|
| gemini-carousel | Menjana carousel slaid demi slaid, dengan langkah kelulusan sebelum gambar dijana | "Buat carousel tentang…" |
| gemini-infographic | Menjana prompt infografik gaya papan putih | "Whiteboard infographic untuk…" |
| quote-post | Menjana grafik petikan (quote) | "Buat quote post" |
| graphic-designer | Memilih antara grafik HTML atau gambar AI, kemudian menghasilkannya | "Design graphic untuk post ini" |
| reels-scripting | Menukar Reel rujukan menjadi skrip anda sendiri | "Script a reel" + URL (perlu Apify dan kunci Google AI) |
| youtube-thumbnail | Menjana prompt thumbnail YouTube yang menarik klik | "Buat thumbnail untuk video…" |
| analytics-dashboard | Menukar eksport analitik menjadi dashboard dan cadangan | Muat naik fail eksport xlsx |

## E. Dokumen dan fail (8)

| Skill | Kelebihan | Cara guna |
|---|---|---|
| docx | Mencipta dan mengedit dokumen Word | "Buat dokumen Word…" |
| pdf | Mencipta, menggabung dan memisah PDF, mengisi borang, dan membuat OCR | "Gabungkan PDF ini" |
| pptx | Mencipta dan mengedit slaid PowerPoint | "Buat slaid pptx…" |
| xlsx | Mencipta dan mengedit spreadsheet, termasuk formula | "Buat spreadsheet harga…" |
| doc-coauthoring | Menulis dokumen bersama secara berstruktur | "Bantu saya tulis proposal" |
| internal-comms | Menulis laporan status, newsletter dalaman dan FAQ | "Tulis laporan status…" |
| brand-guidelines | Menggunakan warna dan tipografi jenama Anthropic | Untuk bahan berjenama Anthropic |
| skill-creator | Mencipta, menguji dan menambah baik skill anda sendiri | "Buat skill baharu untuk…" |

## F. Pemasaran Etsy (15)

| Skill | Kelebihan | Cara guna |
|---|---|---|
| etsy-growth-system | Mengatur semua skill pemasaran dalam 9 fasa | "Strategi Etsy untuk buku saya" |
| product-marketing | Menulis konteks produk yang dibaca oleh skill pemasaran lain | Fasa 0 |
| marketing-psychology | Psikologi pembeli dan teknik persuasi yang jujur | "Kenapa pembeli tak beli?" |
| customer-research | Menganalisis ulasan dan suara pelanggan | Tampal ulasan pembeli |
| competitor-profiling | Membina profil pesaing yang mengasingkan fakta daripada andaian | "Analisis pesaing" |
| etsy-erank-research | Penyelidikan kata kunci dan niche dengan eRank | Perlu akaun eRank |
| pricing | Strategi harga dan pakej | "Berapa patut saya jual?" |
| offers | Merekabentuk tawaran, bundle dan bonus | "Buat tawaran bundle" |
| image | Merancang gambar dan mockup produk | "Brief mockup untuk listing" |
| etsy-listing-helper | Menulis tajuk, 13 tag dan penerangan listing Etsy | "Tulis listing Etsy" |
| copywriting | Menulis copy halaman | "Tulis copy…" |
| copy-editing | Mengemaskan copy sedia ada | "Edit copy ini" |
| cro | Meningkatkan kadar penukaran (conversion) | "Kenapa listing tak convert?" |
| ab-testing | Merancang ujian A/B dan membaca hasilnya | "Uji thumbnail A lawan B" |
| contagious | Strategi word-of-mouth dan viral (kerangka STEPPS) | "Macam mana nak buat produk ini viral?" |

## G. Skill global (2)

| Skill | Kelebihan | Cara guna |
|---|---|---|
| graphify | Membina peta pengetahuan (knowledge graph) projek untuk menjawab soalan tentang struktur kod dan kandungan | "Graphify projek ini" atau tanya tentang projek |
| session-start-hook | Mencipta hook yang berjalan setiap kali sesi bermula | Bila diminta |

## H. Skill terbina Claude Code (15)

| Skill | Kelebihan | Cara guna |
|---|---|---|
| ⌨️ code-review | Menyemak kod untuk mencari bug | `/code-review` |
| ⌨️ security-review | Semakan keselamatan perubahan kod | `/security-review` |
| ⌨️ simplify | Mempermudah kod yang diubah | `/simplify` |
| ⌨️ init | Mencipta fail CLAUDE.md untuk projek | `/init` |
| ⌨️ loop | Menjalankan tugas berulang ikut selang masa | `/loop 30m <tugas>` |
| ⌨️ fewer-permission-prompts | Mengurangkan prompt minta kebenaran | `/fewer-permission-prompts` |
| run | Menjalankan aplikasi untuk melihat hasil perubahan | "Jalankan app ini" |
| claude-api | Rujukan Claude API dan SDK | Soalan tentang Claude API |
| update-config | Mengubah settings.json dan hooks | "Benarkan arahan npm" |
| keybindings-help | Menukar shortcut papan kekunci | "Tukar shortcut…" |
| plugin-authoring | Membuat mod, tema atau slash command sendiri | "Buat slash command…" |
| dataviz | Panduan membina carta dan dashboard | Automatik bila membuat carta |
| artifact-design | Panduan reka bentuk halaman artifact | Automatik bila membuat artifact |
| artifact-diagramming | Panduan melukis rajah dalam artifact | Automatik bila membuat rajah |
| artifact-capabilities | Ciri interaktif artifact, contohnya menyimpan data | Automatik bila diperlukan |

## I. Skill plugin Anthropic (14)

| Skill | Kelebihan |
|---|---|
| anthropic-skills:docs | Dokumen yang boleh dikongsi dan dikomen |
| anthropic-skills:deep-research | Kajian mendalam daripada banyak sumber, dengan laporan |
| anthropic-skills:docx | Versi terbina skill Word |
| anthropic-skills:pdf | Versi terbina skill PDF |
| anthropic-skills:pptx | Versi terbina skill PowerPoint |
| anthropic-skills:xlsx | Versi terbina skill spreadsheet |
| anthropic-skills:skill-creator | Versi terbina skill-creator |
| anthropic-skills:google-workspace | Mengedit Google Docs, Sheets dan Slides |
| anthropic-skills:morning | Ringkasan pagi (morning brief) |
| anthropic-skills:import-memory | Mengimport memori daripada AI lain |
| anthropic-skills:artifact-emulator | Melihat artifact seperti yang pengguna akan lihat |
| anthropic-skills:built-in-browser | Pelayar dalam Claude Desktop |
| anthropic-skills:chrome-browser | Mengawal Chrome anda melalui Claude in Chrome |
| anthropic-skills:computer-use | Mengawal aplikasi di komputer anda |

Nota: docx, pdf, pptx, xlsx dan skill-creator wujud dalam dua versi, iaitu versi projek (kumpulan E) dan versi terbina (kumpulan I). Kedua-duanya berfungsi.

## Gabungan untuk buku mewarna di Etsy

| Tujuan | Skill (ikut urutan) |
|---|---|
| Strategi keseluruhan | `etsy-growth-system` |
| Tulis listing | `etsy-listing-helper` → `copy-editing` → `humanizer` |
| Tetapkan harga dan bundle | `pricing` → `offers` |
| Kandungan Pinterest | `hook-generator` → `gemini-carousel` atau `gemini-infographic` |
| Semak fakta bunga | `fact-checker` |
| Gambar listing | `image` → `prompt-master` |
| Naikkan jualan | `cro` → `ab-testing` |
| Rancang Vol. 2 | `brainstorming` → `writing-plans` |
