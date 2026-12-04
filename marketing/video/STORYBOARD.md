# Video Promosi – Flowers Coloring Book (Little Blooms by Legacy)

## Fail video

| Fail | Tempoh | Untuk | Spesifikasi |
|---|---|---|---|
| `out/Little-Blooms-Etsy-15s.mp4` | 15 s | **Video listing Etsy** (Etsy hanya terima 5–15 saat dan memainkannya tanpa bunyi) | 1440×1080 (4:3, sama nisbah dengan foto listing), 30 fps, H.264, 11.9 MB |
| `out/Little-Blooms-Promo-30s.mp4` | 30 s | Instagram, Facebook, Pinterest, iklan, TikTok (tambah muzik) | 1440×1080, 30 fps, H.264, 22.6 MB |
| `out/storyboard/` | – | Bingkai utama setiap babak + `storyboard_sheet.png` | PNG |

Semua visual datang daripada fail buku sebenar:
- **Kulit buku dan halaman:** dirender terus daripada PDF Edition 3.0.
- **Contoh berwarna:** diwarnakan pada garis lukisan asal buku. Bentuk lukisan tidak diubah, dan versi hitam putih serta berwarna sejajar piksel demi piksel.

Video ini boleh dihasilkan semula dengan arahan berikut: `python make_promo.py etsy | full | stills`.

## Storyboard (versi 30 saat)

| Babak | Masa | Visual | Pergerakan kamera dan animasi | Teks di skrin |
|---|---|---|---|---|
| 1. Kulit buku | 0–4 s | Mockup 3D buku (tebal, tulang buku, bayang-bayang lembut) di atas permukaan linen krim dengan cahaya tingkap semula jadi | Buku berpusing masuk dari sisi sambil terangkat dan memudar masuk; kamera menolak perlahan; jalur cahaya menyapu kulit buku | `LITTLE BLOOMS BY LEGACY` → `Flowers` → `Coloring Book` → garis emas → `30 Beautiful Flowers of Malaysia & the World` (setiap baris naik berperingkat) |
| 2. Selak halaman | 4–9 s | Buku terbuka di atas meja (perspektif dari atas). Kulit dibuka, kemudian halaman diselak: Hibiscus → Sunflower / Heliconia → Moss Rose / Sacred Lotus | Kulit dan halaman berputar 3D pada tulang buku dengan bayang-bayang dan bayang jatuh; kamera menolak perlahan, kemudian zum ke halaman Sacred Lotus | `30 real flowers to colour` / `FUN FACTS ON EVERY FLOWER PAGE` |
| 3. Sebelum dan selepas | 9–15 s | Kad kertas: Sacred Lotus, Heliconia dan Moss Rose. Garis lukisan hitam putih bertukar kepada versi berwarna | Pembahagi emas "slider" bergerak dari kiri ke kanan mendedahkan warna; kad meluncur keluar dan masuk dengan sedikit putaran | `From line art to living colour` / `COLOUR EVERY PETAL YOUR WAY`; label `COLOURED` / `LINE ART` dan nama bunga |
| 4. Boleh dicetak | 15–21 s | Helaian bercetak meluncur ke atas meja dan tersusun seperti kipas: Heliconia, Flower Passport, Sacred Lotus, Garden Word Search, Certificate | Setiap helaian masuk berperingkat dengan lantunan lembut dan bayang-bayang; kamera menolak perlahan | `Printable at home` / `A4 & US LETTER PDF • PRINT ANY PAGE YOU LIKE` |
| 5. Penutup | 21–30 s | Mockup 3D kulit buku sekali lagi, dengan mesej di sebelah kanan | Buku berpusing perlahan dan "bernafas"; jalur cahaya kedua; butang CTA berdenyut lembut | `Bring Nature to Life Through Colors` → `Instant Digital Download` (ikon muat turun) → butang `Get Your Copy Today` → `LITTLE BLOOMS BY LEGACY` |

Peralihan antara babak menggunakan *cross-dissolve* 0.45 s dengan pergerakan yang berterusan, jadi video tidak terasa seperti slideshow.

**Versi Etsy 15 saat:** babak dan susunan yang sama dengan masa dipendekkan, iaitu 2.5 / 3.5 / 3.5 / 2.5 / 3 saat. Babak 3 hanya memaparkan Sacred Lotus dan Heliconia.

## Skrip teks promosi (semua teks yang muncul di skrin)

1. LITTLE BLOOMS BY LEGACY
2. Flowers Coloring Book
3. 30 Beautiful Flowers of Malaysia & the World
4. 30 real flowers to colour – FUN FACTS ON EVERY FLOWER PAGE
5. From line art to living colour – COLOUR EVERY PETAL YOUR WAY
6. Printable at home – A4 & US LETTER PDF • PRINT ANY PAGE YOU LIKE
7. Bring Nature to Life Through Colors
8. Instant Digital Download
9. Get Your Copy Today

**Nota ejaan:** "Through Colors" mengikut ejaan US seperti yang diminta, dan sepadan dengan tajuk "Coloring Book" di kulit. Kapsyen lain mengikut ejaan UK seperti dalam buku ("colour"). Jika mahu seragam, tukar baris 7 kepada "Through Colours".

**Ketepatan dakwaan:**
- "30 real flowers" dan "fun facts on every flower page": betul, kerana ada 30 halaman bunga dan setiap satunya ada kotak "Did You Know?".
- "A4 & US Letter PDF": pastikan **kedua-dua PDF dimuat naik ke Etsy**.
- **Contoh berwarna:** ini contoh pewarnaan sahaja. Buku itu sendiri ialah halaman untuk diwarnakan, dan ia ada panduan "Real colours".

## Cadangan muzik latar

Video listing Etsy dimainkan **tanpa bunyi**, jadi muzik hanya diperlukan untuk versi 30 saat di media sosial dan iklan.

- **Gaya:** piano lembut, ukulele, glockenspiel atau acoustic folk yang ceria. Tempo 90–110 BPM, hangat dan "botanical", tanpa vokal.
- **Sumber bebas royalti:**
  - YouTube Audio Library (percuma). Cari "Acoustic", mood "Bright" atau "Calm".
  - Pixabay Music (percuma untuk kegunaan komersial). Kata kunci: "gentle piano garden", "happy acoustic ukulele", "spring morning".
  - Untuk kualiti premium: Epidemic Sound atau Artlist (langganan). Cari "whimsical acoustic", "floral", "light corporate acoustic".
- **Penyegerakan:**
  - Mulakan dengan nota lembut. Beat pertama di 4 s apabila kulit buku dibuka.
  - Biarkan muzik naik di 9 s semasa warna didedahkan.
  - Tamatkan dengan resolusi di 24–25 s, ketika butang CTA muncul.
  - Fade out pada 29–30 s.
- **Cara menambah muzik:** CapCut atau Canva (seret fail MP3 di bawah video), atau ffmpeg:
  `ffmpeg -i out/Little-Blooms-Promo-30s.mp4 -i music.mp3 -c:v copy -c:a aac -shortest -af "afade=t=out:st=28:d=2" promo-with-music.mp4`

## Cara memuat naik ke Etsy

1. Edit listing → **Photos and video** → **Add a video** → pilih `Little-Blooms-Etsy-15s.mp4`.
2. Etsy menerima video 5–15 saat, dan video dimainkan berulang tanpa bunyi.
3. Video akan muncul dalam galeri bersama 8 foto listing. Nisbah 4:3 sepadan dengan foto, jadi tiada jalur hitam.
