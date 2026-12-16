# Ubah lembaran kerja menjadi misi hutan

Bahagian aktiviti Vol 3 kelihatan hambar bukan kerana jenis aktivitinya salah. Masalahnya, **setiap halaman ialah kotak hijau nipis di atas kertas putih, tanpa "dunia" untuk diterokai**. Haiwan terapung di ruang kosong (p36), atau disusun dalam grid kad yang sama (p38, p39, p42, p45), atau langsung tiada (p37, p43, p46). Ukuran pada PDF semasa menunjukkan 42–69% petak kandungan kosong tanpa dakwat pada lapan daripada sebelas halaman aktiviti, dan warna hanya 0.9–3.5% piksel. Cadangan utama laporan ini ada empat. Pertama, **jadikan setiap halaman satu "hentian" dalam satu misi, "Tapi's Ranger Trail"**, dengan jalur kemajuan "Stop 3 of 11" menggantikan garis tapak kaki yang berulang. Kedua, **letakkan tugasan di dalam satu adegan hutan yang dilukis** (pokok ara, lantai hutan, hutan siang/malam), bukan dalam grid. Ketiga, **gantikan label "Ages 4–6" dengan tiga jejak pilihan (Sprout, Explorer, Ranger)**, dan tambah satu baris "Grown-up tip" pada setiap halaman. Keempat, **lukis Tapi sebagai anak tapir yang realistik, tanpa baju**, yang memberi arahan tetapi tidak menyampaikan fakta. Hampir separuh daripada perubahan ini boleh dibuat **sekarang** dengan aset sedia ada: 5 haiwan terasing, 25 medalion, 4 gambar dekat dan bahagian hutan vektor yang sudah ada dalam kod. Separuh lagi bergantung pada dua jenis seni yang pemilik perlu sediakan: **set pose Tapi** dan **lebih banyak haiwan "cut-out" seluruh badan**. Satu kaveat penting: tangkapan skrin yang ditanda oleh pemilik ialah binaan lama. p42 dalam gambar itu masih ada pokok "lolipop", dan p40 belum ada kotak "Draw a flower". Jadi pemilik patut melihat PDF semasa dahulu sebelum memutuskan apa yang masih mengganggu.

Nota bahasa: huraian dalam Bahasa Melayu. Teks yang akan dicetak pada halaman dikekalkan dalam bahasa Inggeris dan ditulis dalam tanda petik, kerana buku ini dalam bahasa Inggeris. Rujukan fail tempatan ditulis relatif kepada `/home/user/claude-omniroute/`. "Sekarang" bermaksud boleh dibina dengan aset sedia ada. "Seni baharu" bermaksud perlu lukisan daripada pemilik.

## Sebelas halaman berkongsi satu acuan, jadi semuanya terasa sama

Audit PDF A4 semasa (dibina 14 Dis 2026) mendapati **tujuh unsur yang berulang pada hampir setiap halaman**: garis tapak kaki di bawah setiap tajuk, kotak hijau 1.6 px dengan tab label, cakera nombor emas, medalion bulat, petak tulis/tanda, pil umur berbentuk daun, dan pengaki yang sama. Semuanya di atas kertas putih tulen, dengan emas sebagai satu-satunya warna aksen ([extra_pages.py](books/vol3_rainforest_animals/tools/extra_pages.py); [layout.py](books/vol3_rainforest_animals/tools/layout.py)). Acuan "grid kad" digunakan pada 6 daripada 11 halaman aktiviti. Jenama siri tidak menjadi masalah, kerana Vol 2 menggunakan sistem tajuk dan kotak yang sama. Yang membosankan ialah **susun atur yang tidak pernah berubah**.

| Halaman | Petak kosong | Masalah utama yang dilihat |
|---|---|---|
| p35 Shadows & Close-ups | 56% | Dua kotak bertindan dengan susunan "nombor–titik–titik–huruf" yang sama; lorong kosong panjang |
| p36 Count | 47% | 20 haiwan terapung di ruang putih, tiada pokok atau tanah |
| p37 Maze tenggiling | **69%** | Halaman paling kosong; cerita hanya dalam teks; tenggiling tidak di pintu masuk |
| p38 Who Eats What? | 42% | Jadual 6 × 6 = 36 petak yang sama, rupa borang data |
| p39 Day or Night? | 27% | Lapan kad tinggi dengan jalur kosong di tengah |
| p40 Dot-to-dot | 57% | Separuh bawah ialah kotak kosong "Draw a flower" tanpa panduan |
| p41 Other half | 46% | Kemas, tetapi separuh kanan memang kosong |
| p42 Who Lives Where? | 21% | Satu-satunya hutan yang dilukis, tetapi haiwan tidak berada di dalamnya; sari kata panjang |
| p43 Word search | 49% | Teks sahaja, sifar ilustrasi, jalur kosong di atas |
| p44 Maze enggang | 53% | Cerita baik, tetapi tiada pokok atau buah ara dilukis |
| p45 Record Breakers | 21% | 24 medalion, banyak yang berulang; lapan ayat untuk dibaca |
| p46 Passport | 51% | 30 bulatan bergaris putus, tiada seni |

Sumber jadual: ukuran pada render 70 dpi dan pemerhatian halaman ([activities.py](books/vol3_rainforest_animals/tools/activities.py); [PDF semasa](books/vol3_rainforest_animals/output/Rainforest_Animals_of_Malaysia_Vol3_A4.pdf)). Dua halaman yang paling kuat sebagai asas ialah **p42**, yang mempunyai hutan vektor sebenar, dan **p44**, yang mempunyai cerita yang bagus. Kedua-duanya menunjukkan arah yang betul tetapi belum sampai ke situ.

Tapi, maskot yang diperkenalkan pada p4 ("Hello! I am Tapi, a baby Malayan tapir..."), **tidak pernah dilihat oleh pembaca**. Fungsi `tapi()` mencari `art/canva/*tapi_mascot.png`, tetapi fail itu tidak wujud, jadi ikon tapak kaki/biji digunakan sebagai ganti pada p40 dan p45. Prompt Canva untuk `00_tapi_mascot.png` sudah ditulis tetapi belum dihasilkan ([CANVA_PROMPTS.md](books/vol3_rainforest_animals/art/CANVA_PROMPTS.md)). Satu-satunya alat "misi" merentas halaman ialah penjejak 11 daun pada sijil p47, dan tiada halaman aktiviti yang merujuknya.

Penandaan pemilik membulatkan seluruh bahagian aktiviti (p35, 36, 39, 40, 42, 43, 45), dan ada bulatan kedua yang lebih kecil pada rajah lapisan hutan p42. Penandaan itu tidak menyatakan sama ada bulatan p42 bermaksud "suka ini" atau "ubah ini". Laporan ini menganggap seluruh bahagian perlu lebih hidup, dan p42 ialah model yang patut dibesarkan, bukan dibuang.

## Konteks, pilihan dan haiwan yang realistik membentuk peraturan reka bentuk

Tiga dapatan kajian paling banyak mempengaruhi cadangan ini. Pertama, **konteks yang bermakna dan pilihan kecil meningkatkan motivasi**. Cordova dan Lepper (1996) mendapati aktiviti aritmetik yang diberi konteks cerita, dipersonalisasi, dan memberi pilihan kecil menghasilkan peningkatan "dramatik" dalam motivasi, kedalaman penglibatan dan jumlah yang dipelajari ([Kellogg/Northwestern](https://www.kellogg.northwestern.edu/academics-research/research/detail/1996/intrinsic-motivation-and-the-process-of-learning-beneficial-effects); snippet). Meta-analisis Patall dan rakan (2008) ke atas 41 kajian mendapati pilihan meningkatkan motivasi dan prestasi, dengan **kesan yang lebih kuat pada kanak-kanak berbanding orang dewasa** ([PubMed](https://pubmed.ncbi.nlm.nih.gov/18298272/)). Itulah asas untuk bingkai misi, kotak "Ranger name", dan pilihan jejak pada setiap halaman.

Kedua, **haiwan yang bercakap atau berpakaian mengurangkan pembelajaran fakta pada kanak-kanak kecil**. Dalam kajian Ganea dan rakan (2014), kanak-kanak 3–5 tahun yang melihat gambar dan bahasa antropomorfik belajar lebih sedikit fakta baharu tentang haiwan, terutamanya yang paling muda ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3989584)). Jadi Tapi patut dilukis sebagai **anak tapir yang realistik** (belang dan tompok "macam tembikai" yang memang bersumber dalam buku ini), **tanpa topi atau baju**. Tapi hanya memberi salam, arahan dan galakan. Fakta disampaikan oleh suara pencerita atau dalam kotak "Wild Fact", bukan melalui mulut Tapi. "Renjer" dalam cerita ialah kanak-kanak itu sendiri.

Ketiga, **ganjaran yang dijanjikan boleh membunuh minat**. Kanak-kanak prasekolah yang dijanjikan sijil kerana melukis kemudiannya kurang melukis dalam masa bebas (Lepper, Greene & Nisbett 1973) ([Ulber et al. 2016](https://www.eva.mpg.de/documents/Wiley-Blackwell/Ulber_Extrinsic_ChildDev_2016_2327864.pdf); snippet). Meta-analisis 128 kajian oleh Deci, Koestner dan Ryan pula mendapati ganjaran ketara yang dijangka melemahkan motivasi dalaman, **lebih kuat pada kanak-kanak** ([PubMed](https://pubmed.ncbi.nlm.nih.gov/10589297/)). Oleh itu halaman aktiviti tidak patut berkata "finish to EARN your certificate". Sijil p47 dibingkaikan sebagai **raikan penerokaan**, dan penjejak daun berfungsi sebagai rekod perjalanan, bukan bayaran. Begitu juga, pujian dalam kotak tip patut memuji usaha dan cara, bukan kepandaian. Kanak-kanak yang dipuji kerana pandai memilih tugasan yang lebih mudah (Mueller & Dweck 1998) ([Columbia PDF](https://www.columbia.edu/cu/psychology/courses/3615/Readings/Mueller_Dweck.pdf)).

Dari sisi visual, Highlights memberi panduan yang paling jelas. **Adegan yang lucu memberitahu kanak-kanak "ini seronok, cuba"**, manakala adegan serius terasa menakutkan. Untuk umur 0–6, humor bermaksud gabungan lucu atau situasi pelik. Untuk 6+, jenaka bijak atau permainan kata. Objek yang disorok mesti "clear and fair", campuran mudah dan sukar, dan **petunjuk gambar di sebelah perkataan membantu kanak-kanak yang belum membaca** ([Highlights Parents](https://parents.highlights.com/science-of-hidden-pictures-puzzles)). Highlights juga menyatakan teka-teki hitam-putih lebih sukar daripada berwarna kerana kanak-kanak bergantung pada bentuk dan tekstur. Bagi buku putih mesra pencetak ini, maksudnya ialah bentuk haiwan perlu jelas dan latar perlu lebih ringan daripada haiwan. Where's Wally menggunakan **senarai semak di tepi adegan** dan watak tetap yang disorok pada setiap halaman ([Wikipedia](https://en.wikipedia.org/wiki/Where%27s_Wally%3F); snippet). Di pasaran Etsy, matching biasa dijual dengan cangkuk cerita, contohnya "Sleepover: Find My Bed & Tuck Me In", dan habitat matching serta lapisan hutan hujan memang lazim ([Etsy market](https://www.etsy.com/market/rainforest_busy_book)). Twinkl pula menyokong pendirian pemilik: hitam-putih boleh menjadi ciri, bukan kelemahan, kerana ia "gives learners room to add their own colour" dan mengurangkan kekusutan visual ([Twinkl](https://www.twinkl.bg/blog/teacher-budget-survival-print-less-reuse-more-still-teach-well)).

Dari sisi pembelajaran, bukti paling kukuh ialah **trek nombor linear**. Permainan papan 1–10 yang lurus meningkatkan kemahiran nombor kanak-kanak prasekolah, tetapi versi petak warna tidak berkesan ([Siegler 2009](https://www.cmu.edu/dietrich/psychology/cs/research-teaching/docs/SieglerBoardGamesCDPerp2009.pdf)). Ini membentuk semula p36. **Carian perkataan pula paling lemah**: seorang perunding Reading Rockets tidak tahu ada kajian yang menyokongnya ([Reading Rockets](https://www.readingrockets.org/blogs/sound-it-out/are-word-searches-waste-instructional-time)). Maze, sambung titik dan cari objek tiada kajian hasil langsung. Nilainya ialah latihan motor halus dan keseronokan, jadi format ini diberi tugas sebagai "pemanas badan" yang menyeronokkan, digandingkan dengan satu fakta. Akhir sekali, **perbualan orang dewasa menambah nilai**. Bacaan dialogik (soalan terbuka, kembangkan jawapan anak) menambah kesan perbendaharaan kata secara sederhana ([UWO excerpt, Mol et al. 2008](https://www.uwo.ca/fhs/lwm/teaching/EBP/2011_12/Nyentap.pdf); snippet), dan bahasa ruang ibu bapa semasa bermain teka-teki meningkatkan manfaatnya ([Levine 2012, PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3289766)). Inilah asas jalur "Grown-up tip".

Satu batasan perlu dinyatakan. Tiada kajian yang ditemui tentang label kesukaran dalam buku aktiviti, pasport atau cop, atau kunci jawapan bercetak untuk kanak-kanak kecil. Cadangan dalam bahagian tersebut ialah inferens daripada teori pilihan dan motivasi, bukan dapatan langsung. Tiada ujian dengan kanak-kanak sebenar dibuat dalam kajian ini.

## Satu misi, satu pemandu dan tiga jejak menyatukan sebelas halaman

### Misi: "Tapi's Ranger Trail", sebelas hentian dari pintu hutan ke sarang enggang

Bahagian aktiviti dibingkaikan sebagai satu perjalanan. Kanak-kanak ialah renjer muda, dan Tapi membawanya melalui hutan. Setiap halaman ialah satu hentian, dan nama halaman ditulis sebagai misi, contohnya "Mission 3: Help the pangolin find supper". Bingkai ini ringan. Ia hanya ayat pembuka dan nombor hentian. Tugasan sebenar kekal sebagai isi pembelajaran.

Perubahan visual yang paling murah dan paling berkesan ialah **menggantikan garis tapak kaki di bawah tajuk** (yang muncul pada setiap halaman p35–p46 dan p48) dengan **jalur kemajuan 11 hentian**. Jalur ini ialah satu laluan kecil dengan 11 daun, dan daun halaman semasa diserlahkan bersama teks "Stop 3 of 11". Ia dibina dengan vektor dalam `trail_svg()` yang sudah ada, dan sepadan terus dengan penjejak 11 daun pada sijil p47. Jadi misi kelihatan pada setiap halaman, bukan hanya di hujung. Keadaan: **sekarang**.

Bagi kanak-kanak 7–10, satu lapisan pilihan boleh ditambah: **kata rahsia**. Sepuluh halaman yang mempunyai jawapan tunggal (semua kecuali p41) masing-masing menyimpan satu huruf, yang diletakkan supaya hanya jawapan betul membawa kepadanya. Contohnya, huruf berada pada laluan betul maze, atau di sebelah padanan betul. Sepuluh huruf itu mengeja **RAINFOREST**, ditulis dalam kotak kod pada sijil p47. Kunci p48 menunjukkan setiap huruf. Format kod dan misi ini lazim dalam "printable escape room" kanak-kanak, dan secret code dilaporkan berkesan untuk K–2 ([WeAreTeachers](https://www.weareteachers.com/free-printable-secret-code-worksheets/0); snippet). Keadaan: **sekarang dari segi seni**, tetapi menambah kerja kod dan kunci. Ini keutamaan rendah.

### Pemandu: Tapi yang kelihatan, realistik dan tidak mengajar fakta

Tapi muncul pada setiap halaman aktiviti dalam salah satu daripada tiga cara. **(a) Di penjuru dengan belon arahan**: satu ayat pendek bermula dengan kata kerja, seperti "Can you help me find my friends?". **(b) Tersorok kecil dalam adegan** sebagai cabaran "Find Tapi" pada halaman adegan (p35, p36, p39, p42). Ini mengikut idea watak tetap Wally. **(c) Dalam pose yang lucu tetapi realistik**: tidur di sebelah "Day", hidung panjangnya mencium bunga, atau mengintai dari belakang daun. Peraturan suara: Tapi boleh menyapa, memberi arahan, memberi petunjuk ("Not sure? Turn the book upside down for a clue") dan memuji usaha ("You tried another path. That's what rangers do!"). **Tapi tidak menyatakan fakta sains.** Fakta diletak dalam kotak "Wild Fact" berasingan. Ini mengikut amaran Ganea (2014).

Ada satu pilihan lain yang patut diketahui pemilik. Projek lama Nature Quest mempunyai watak manusia "Junior Nature Explorer" dalam 4 pose (melambai, menunjuk, peta, buku nota), dilukis dengan vektor kod dalam `explorer.py` ([explorer.py](books/Little-Blooms-Volume-3/03_Characters/explorer.py)). Watak manusia lebih selamat dari segi kajian Ganea. Namun gayanya ialah kartun berwarna yang bercanggah dengan seni garis realistik Vol 3. Tapi pula sudah dijanjikan pada p4. Laporan ini mengesyorkan **Tapi sebagai pemandu utama**, manakala versi garis watak penjelajah boleh diuji kemudian sebagai "renjer" pada sijil sahaja.

### Tiga jejak menggantikan label umur

Pil "Ages 4–6 / 6–8 / 8–10" pada halaman diganti dengan **tiga nama jejak dan ikon daun yang sama**: "Sprout" (1 daun), "Explorer" (2 daun) dan "Ranger" (3 daun). Pemetaan umur hanya dinyatakan dalam kotak dewasa pada p3. Sebabnya, kanak-kanak 7 tahun mungkin mengelak bahagian bertanda "4–6", dan kanak-kanak 5 tahun mungkin rasa tidak dialu-alukan pada "8–10". Label mengikut jejak membolehkan kanak-kanak **memilih sendiri**, yang selari dengan dapatan Patall. Sedapat mungkin setiap halaman mempunyai dua tahap supaya adik-beradik boleh bekerja bersebelahan, dan satu kotak kecil "Ranger Challenge" untuk yang lebih tua. Ini kesinambungan daripada sistem daun laporan terdahulu, cuma teks umur dipindahkan ke p3. Keadaan: **sekarang** (ubah `level()` dan teks p3).

### Jalur "Grown-up tip" pada setiap halaman

Satu jalur nipis di bawah setiap halaman mengandungi satu atau dua soalan terbuka untuk orang dewasa. Contohnya, pada maze: "Ask: Which way did you turn? Why not the other path?" Pada isihan: "Ask: How did you decide? Can you sort them another way?" Pada kiraan: "Count on together from the number you are on." Tip memuji cara ("You checked every shadow carefully"), bukan kepandaian. Ia pendek dan pilihan, jadi halaman masih berfungsi untuk kanak-kanak 8–10 yang bekerja sendirian. Keadaan: **sekarang**.

### Peraturan rupa: lebih banyak garis, bukan lebih banyak dakwat

Halaman kekal putih dan mesra pencetak. "Kaya" dicapai melalui **tekstur garis** (urat daun, corak kulit kayu, paku-pakis), bukan blok hitam atau latar gelap. Warna jenama (hijau, emas, teal) hanya pada elemen kecil: reben tajuk, daun kemajuan, bintang. Setiap halaman mempunyai **satu tugasan utama** yang menguasai halaman (anggaran reka bentuk: kira-kira dua pertiga halaman ialah adegan; ini bukan angka bersumber), ditambah paling banyak satu kotak bonus. Arahan untuk jejak Sprout ditulis dalam satu ayat pendek dengan ikon (pensel, mata, gunting), dalam saiz besar. Sumber reka bentuk buku kanak-kanak mencadangkan kira-kira 14–24 pt untuk pembaca muda ([Inventing Reality Editing](https://inventingrealityediting.com/2025/11/03/how-to-select-a-font-for-your-childrens-book/); snippet). Saiz sebenar dalam binaan semasa belum disemak terhadap julat ini. Halaman masih perlu muat pada US Letter selepas skala 0.94.

## Cadangan halaman demi halaman

Jadual ringkasan di bawah diikuti nota setiap halaman. Lajur "Sekarang?" bermaksud sama ada versi yang boleh dicetak boleh dibina hari ini. Tanda "lebih baik dengan seni baharu" bermaksud versi sekarang boleh dicetak, tetapi akan jadi lebih baik selepas seni baharu tiba. Aktiviti dan fakta yang sudah disemak dalam laporan terdahulu dikekalkan. Yang berubah ialah **bentuk** halaman.

| Hlm | Sekarang | Menjadi | Aset | Sekarang? |
|---|---|---|---|---|
| 35 | Dua kotak padanan bertindan | "Mission 1: Shadows at the Forest Gate": bayang tersorok dalam jalur hutan senja, dipadankan dengan "foto renjer"; tahap 2 melalui bingkai teropong | 4 `sil_`, 4 `iso_`, 4 `zoom_`, hutan vektor | Ya; Tapi mengintai = seni baharu |
| 36 | 20 haiwan terapung | "Mission 2: Count at the Fig Tree": haiwan di dalam pokok ara; kira dengan mewarna batu loncatan 1–10 | 5 `iso_`, `_crown`, batang, ikon ara | Ya |
| 37 | Maze kosong | "Mission 3: Pangolin's Supper": maze di lantai hutan, tenggiling besar di pintu masuk, busut dengan semut di hujung, semut di sepanjang laluan | `iso_pangolin`, `termite_mound`, paku-pakis, kayu tumbang | Ya |
| 38 | Jadual 36 petak | "Mission 4: Lunchtime in the Forest": enam "stesen makanan" dilukis; anak panah dari makanan ke haiwan; rantai bonus | 6 medalion, `food_icon` dibesarkan | Ya; lebih baik dengan cut-out |
| 39 | Lapan kad | "Mission 5: Day Shift, Night Shift": adegan terbelah siang/malam; garis dari haiwan ke sisi yang betul | 8 medalion, matahari/bulan, hutan vektor dengan garis hatch | Ya; Tapi tidur = seni baharu |
| 40 | Butterfly + kotak bunga kosong | "Mission 6: Who's Hiding in the Mist?": sambung titik + kebun bunga berpanduan | `dots_`, `dotin_` birdwing, batang bunga vektor | Ya |
| 41 | Dua separuh | "Mission 7: Fix the Ranger's Torn Photos": tepi foto koyak, panduan langkah lukisan | 2 `half_` | Ya |
| 42 | Lajur hutan + 9 kad | "Mission 8: Find Everyone a Home": hutan selebar halaman, haiwan di sekeliling, garis ke lapisan | `forest_svg` diperluas, 8 medalion | Ya; lebih baik dengan cut-out |
| 43 | Grid teks | "Mission 9: Ranger's Name Hunt": carian perkataan dengan petunjuk gambar di sebelah setiap perkataan | grid sedia ada + medalion kecil | Ya |
| 44 | Maze padat | "Mission 10: Dad Hornbill's Figs": maze di dalam pokok ara tinggi, paruh Mum mengintai di celah sarang | `nest_tree`, ikon ara, medalion enggang | Ya; lebih baik dengan enggang terbang |
| 45 | 8 kad × 3 medalion | "Mission 11: Forest Champions": lapan reben rekod dengan ikon, satu garis ke setiap juara (8 medalion, bukan 24) | 8 medalion, ikon vektor | Ya |
| 46 | 30 bulatan kosong | "My Ranger Passport": bingkai setem bertepi bergerigi, setiap satu dengan nama, halaman dan petunjuk kecil | vektor | Ya; ikon kecil 30 haiwan = seni baharu |
| 47 | Sijil | Sijil + Tapi meraikan + kotak kata rahsia + ayat "for exploring" | sedia ada | Ya; Tapi = seni baharu |
| 48 | Kunci | "Ranger's Notebook": kunci yang dijana + kata rahsia + satu "Did you know?" per hentian | sedia ada | Ya |

### p35: bayang dalam hutan, bukan di dalam baris

Separuh atas (Sprout) menjadi satu jalur hutan senja yang dilukis dengan vektor. Empat bayang kelabu cerah disorok secara adil di dalamnya: rama-rama atlas pada batang pokok, kubung sedang meluncur, keluang tergantung pada dahan, dan tenggiling di tanah. Di bawah jalur ada empat "foto renjer" (haiwan terasing dalam bingkai foto). Kanak-kanak melukis garis dari bayang ke foto. Separuh bawah (Explorer) mengekalkan empat gambar dekat, tetapi dalam **bingkai teropong** dan bukan bulatan biasa, dipadankan dengan nama. Satu kotak kecil "Ranger name: ________" di sudut atas memulakan misi. Ini personalisasi ala Cordova dan Lepper. Sebab: mekanik padanan yang sama kini terasa seperti "mencari" di dalam hutan. Bayang kelabu masih perlu diuji cetak supaya keluar kelabu cerah ([PRINT_CHECKS_3.2.md](books/vol3_rainforest_animals/PRINT_CHECKS_3.2.md)).

### p36: kiraan di pokok ara dan trek nombor linear

Dua puluh haiwan terasing yang sama dipindahkan ke dalam **satu pokok ara besar**. Keluang tergantung pada dahan, rama-rama di sekitar bunga, kubung pada batang, dan tenggiling di akar atau tanah. Penempatan menggunakan benih tetap dengan assert, mengikut amalan kod sedia ada. Baris jawapan "write the number" diganti dengan **lima baris batu loncatan bernombor 1–10**, satu baris setiap haiwan, dan kanak-kanak mewarna satu batu bagi setiap haiwan yang dijumpai. Ini perwakilan trek linear yang disokong Siegler. Explorer: "How many animals altogether?" (20) dan "Which animal is the most?". Satu perkara belum diuji: sama ada bentuk `iso_` keluang sesuai untuk "tergantung" atau perlu diputar atau dibalikkan. Ini perlu dilihat pada lembaran kenalan.

### p37: maze tenggiling yang hidup di lantai hutan

Maze kekal lebar dan mudah (Sprout), tetapi dibesarkan untuk mengisi halaman, dan dibingkai dengan sempadan lantai hutan: paku-pakis, daun reput, cendawan dan kayu tumbang (semua sudah ada dalam `forest_svg`). Tenggiling terasing yang besar diletakkan **di pintu masuk**, bukan di sebelah teks. Busut anai-anai di hujung dilukis dengan semut kecil. Lima semut diletakkan di sepanjang laluan betul ("Count the ants on your way!"). Ini menambah kiraan kecil tanpa menambah halaman. Bahan ini menangani masalah halaman paling kosong (69%) tanpa mengecilkan lorong maze. Lebar laluan masih perlu diuji cetak.

### p38: makan tengah hari di hutan menggantikan jadual 36 petak

Jadual tanda dibuang. Enam "stesen makanan" dilukis dalam satu adegan (pokok ara berbuah, bunga dengan madu bunga, sarang lebah, semak daun, busut anai-anai, pokok buah), dengan enam haiwan di sekelilingnya. Kanak-kanak melukis **anak panah dari makanan ke haiwan**, dengan petunjuk "→ means 'is food for'". Reka bentuk ini dikekalkan daripada laporan terdahulu kerana ia mengelak tiga salah tanggapan rantai makanan yang didokumenkan ([Oak National Academy](https://www.thenational.academy/teachers/programmes/science-primary-ks2/units/more-about-food-chains/lessons/simple-food-chains)). Keluang mendapat dua anak panah (buah dan madu bunga). Rantai bonus Ranger kekal: flower → insect → orchid mantis. Medalion masih ada sisa daun daripada lukisan asal, jadi versi sekarang boleh dicetak, tetapi versi dengan haiwan cut-out seluruh badan yang "sedang makan" akan lebih meyakinkan.

### p39: syif siang dan syif malam dalam satu adegan terbelah

Lapan kad diganti dengan **satu adegan yang dibelah dua**: kiri hutan siang dengan matahari, kanan hutan malam dengan bulan dan bintang. Malam digambarkan dengan garis hatch, bukan blok hitam, supaya jimat dakwat. Lapan medalion berada di lajur tengah, dan kanak-kanak melukis garis ke sisi yang betul. Ini cangkuk cerita gaya "Tuck Me In" yang laku di Etsy. Bonus Explorer kekal: "Many night animals have very big ____". Jenaka untuk Sprout: Tapi tidur lena di sisi siang. Tapir memang "mostly at night" dalam data buku, dan satu laporan lawatan di Taman Negara melihat tapir pada waktu malam ([mammalwatching PDF](https://www.mammalwatching.com/wp-content/uploads/2016/08/Malayan-Tapir-Malaysia-June-2018.pdf); snippet). Oleh sebab itu Tapi tidak boleh menjadi salah satu jawapan bertanda sehingga fakta ini disahkan dengan sumber penuh. Tiga jawapan NIGHT (kera hantu, kubung, tenggiling) dan satu DAY (cicak terbang) masih dalam senarai semakan cetak.

### p40: "Who's hiding in the mist?" dan bunga yang berpanduan

Sambung titik 1–30 kekal, tetapi dibingkaikan sebagai misteri: "Someone is hiding in the mist. Join the dots to find out!" Nama rama-rama tidak ditulis di atas, dan didedahkan melalui kotak Wild Fact selepas siap. Kotak bunga kosong di bawah diganti dengan **kebun bunga berpanduan**. Tiga batang bunga sudah dilukis, dengan arahan langkah: "1. Draw a round middle. 2. Add five petals. 3. Draw a leaf." Panduan ini penting kerana kesan "drawing to learn" bergantung pada tahap panduan ([Fiorella & Zhang 2018](https://ecrhub.org/publications/drawing-boundary-conditions-learning-drawing); snippet). Syarat lama kekal: halaman ini hanya dicetak jika lukisan Rajah Brooke menunjukkan sayap depan yang tajam.

### p41: baiki foto renjer yang koyak

Dua separuh (rama-rama atlas dengan grid, Rajah Brooke tanpa grid) kekal, tetapi dibingkai sebagai **foto yang koyak di tengah**, dengan tepi koyak yang dilukis. Ayat misi: "Oh no, the ranger's photos are torn! Draw the missing half." Tambah tiga petunjuk berpanduan, contohnya "Look at the big eye spots", dan satu Wild Fact pilihan tentang hujung sayap rama-rama atlas, yang sudah ada dalam data haiwan. Halaman ini tidak ada jawapan tunggal, jadi tiada huruf rahsia.

### p42: hutan selebar halaman dan haiwan yang mencari rumah

Inilah halaman yang paling dekat dengan arah baharu, jadi ia dibesarkan, bukan diganti. Lajur hutan 70 mm dilebarkan menjadi **adegan selebar halaman**: kanopi, bawah kanopi, lantai hutan dan sungai. `forest_svg()` boleh diparameter semula untuk tujuan ini. Lapan haiwan berada di sekeliling tepi halaman. Kanak-kanak melukis garis dari setiap haiwan ke **tempat kosong bertanda di dalam lapisan yang betul**, bukan menulis huruf dalam petak. Sari kata panjang "A rainforest has layers, like a tall building..." dipendekkan kepada satu baris, dan ikon bangunan kecil diletakkan di tepi. Bonus Ranger kekal: "Draw two lines for the sun bear." Tapi tersorok kecil di tebing sungai. Jawapan biawak air (sungai) dan beruang madu (tanah dan pokok) masih dalam senarai semakan cetak.

### p43: carian perkataan dengan petunjuk gambar

Grid 12 × 12 dan kuota arah kekal, kerana carian perkataan ialah format teras yang dicari pembeli. Namun setiap perkataan dalam senarai diberi **medalion kecil di sebelahnya**. Ini membantu kanak-kanak yang belum membaca lancar, dan sekaligus mengisi jalur kosong di bahagian atas. Petunjuk gambar di sebelah perkataan ialah amalan Highlights yang disebut menyokong literasi tanpa mengira tahap membaca. Bonus Ranger: dua perkataan Melayu pepenjuru (KANCIL, GAJAH). Satu pilihan tambahan untuk kemudian ialah **huruf yang tidak digunakan mengeja satu mesej**, contohnya mesej pendek tentang hutan. Mekanik ini klasik, tetapi memerlukan bilangan huruf yang tepat, jadi kod pembina grid perlu diubah. Satu alternatif yang lebih bermakna dari segi pembelajaran ialah silang kata bergambar, kerana ia memerlukan ingatan, bukan sekadar pengecaman ([NSTA](https://www.nsta.org/blog/games-vocabulary)). Namun ia menambah kerja dan bertindih dengan carian perkataan, jadi kekal sebagai simpanan.

### p44: maze di dalam pokok ara enggang

Maze sukar (Ranger) kekal, tetapi **dipasang di dalam bentuk pokok ara yang tinggi**. Bapa enggang bermula di kanopi bersama buah ara, dan matlamatnya ialah lubang sarang di batang dengan celah kecil dan paruh ibu yang mengintai. `nest_tree` sudah ada dalam kod. Buah ara kecil boleh ditabur sepanjang laluan sebagai hiasan. Ini mengubah cerita yang sudah baik daripada satu baris teks kepada gambar. Enggang terbang seluruh badan (seni baharu) akan lebih baik daripada medalion kepala.

### p45: juara hutan dengan lapan garis, bukan 24 medalion

Lapan kad dengan tiga medalion setiap satu diganti dengan **dua lajur**. Di kiri, lapan reben rekod, setiap satu dengan ikon vektor (pembaris untuk "longest", penimbang untuk "heaviest", kaca pembesar untuk "smallest"). Di kanan, lapan juara dalam medalion. Kanak-kanak melukis satu garis dari reben ke juara. Bebanan bacaan berkurang kerana ikon membantu meneka, dan medalion tidak lagi berulang. Kelemahannya: pilihan pengalih hilang, jadi teka-teki ini jadi lebih mudah. Untuk mengimbangi, kotak Ranger Challenge boleh menambah: "Which champion lives only in Borneo?" Kad gaya "Top Trumps" yang boleh dipotong sesuai sebagai fail bonus, bukan dalam buku.

### p46–p48: pasport, sijil dan kunci yang menutup cerita

**Pasport p46** mengekalkan 30 slot, tetapi setiap slot menjadi **bingkai setem bertepi bergerigi** dengan nama dan nombor halaman. Kepala halaman dilukis seperti kulit pasport ("Ranger Passport, Republic of the Rainforest"). Kanak-kanak melukis setem mini atau menanda. Dengan seni baharu, setiap setem boleh mempunyai ikon garis kecil haiwan itu dalam kelabu cerah untuk diwarna. Pasport ini berfungsi sebagai **rekod lawatan**, bukan bayaran, dan boleh diisi mengikut apa-apa susunan.

**Sijil p47** mengekalkan bingkai, nama, tiga ikrar pemuliharaan dan penjejak 11 daun. Tambahannya: Tapi meraikan di penjuru, kotak kata rahsia "RAINFOREST" (jika dibina), dan ayat yang meraikan penerokaan, contohnya "for exploring the rainforest trail", bukan "for earning". Ini mengikut amaran tentang ganjaran yang dijanjikan.

**Kunci p48** kekal dijana daripada fungsi `key()` setiap halaman. Ia dibingkai semula sebagai "Ranger's Notebook". Tambahannya ialah kata rahsia, dan satu "Did you know?" pendek bagi setiap hentian. Ini memberi maklum balas berkaitan tugasan (task-level feedback), iaitu jenis maklum balas yang lebih berkesan menurut Hattie dan Timperley ([PDF](https://www.uky.edu/~gmswan3/575/Hattie_Timperly_2007.pdf); snippet). Ia juga menutup "jurang ingin tahu" yang dibuka pada setiap halaman. Satu petunjuk terbalik di bawah halaman aktiviti (idea "flip it" Highlights) boleh menjadi petunjuk sebelum melihat kunci.

## Apa yang digugurkan, dan apa yang tidak dimasukkan ke dalam buku

| Gugurkan | Sebab |
|---|---|
| Jadual tanda 36 petak (p38) | Rupa borang data; diganti adegan stesen makanan |
| Grid 24 medalion berulang (p45) | Visual berulang dan bacaan berat; diganti 8 reben + 8 juara |
| Garis tapak kaki di bawah setiap tajuk (p35–p46) | Hiasan yang tiada makna; diganti jalur kemajuan "Stop X of 11" |
| Pil "Ages 4–6/6–8/8–10" pada halaman | Label umur boleh membuat kanak-kanak mengelak; diganti Sprout/Explorer/Ranger, umur dipindah ke p3 |
| Haiwan terapung di ruang putih (p36), kotak bunga tanpa panduan (p40), jalur kosong (p43) | Ruang kosong tanpa tugas; diganti adegan atau panduan |
| Sari kata panjang p42 | Terlalu banyak bacaan untuk 4–6 |
| Fakta yang disampaikan melalui mulut Tapi | Risiko antropomorfisme (Ganea 2014); fakta pindah ke kotak Wild Fact |
| Ayat "earn" pada mana-mana halaman | Ganjaran yang dijanjikan melemahkan minat (Deci et al. 1999) |

Beberapa idea dari kajian visual sengaja **tidak** dimasukkan ke dalam 50 halaman: topeng, boneka jari, lencana atau pelekat untuk dipotong, kad "Top Trumps", permainan papan "Race to the Canopy" dengan pemutar klip kertas, dan diorama kotak kasut. Pendirian laporan terdahulu kekal: **memotong halaman merosakkan buku**, dan permainan papan tiada kunci. Kesemua ini lebih baik dijual sebagai **fail bonus berasingan**, kerana Etsy membenarkan sehingga 5 fail. Ia juga bergantung pada seni Tapi. "Cari beza" juga terus ditolak kerana memerlukan suntingan seni manual. "Who flies or glides?" kekal sebagai simpanan pertama sebaik lukisan katak terbang dibaiki. Penyenaraian Etsy patut menyebut bahawa halaman maze dan cari-objek boleh dilaminasi dan digunakan semula dengan pen papan putih. Ulasan yang memuji pek yang "laminated... reused several times" menunjukkan ini dihargai pembeli ([Etsy reviews](https://www.etsy.com/in-en/shop/Elenadiyart/reviews?page=2); snippet).

## Seni baharu yang hanya pemilik boleh sediakan

Kod boleh melukis hutan, laluan, bingkai dan ikon. Namun dua perkara memerlukan lukisan sebenar dalam gaya garis yang sama dengan 30 lukisan Canva: hitam di atas putih, ketebalan garis yang sama, kira-kira 2400 px, dan latar kosong.

| Keutamaan | Seni | Spesifikasi | Membuka |
|---|---|---|---|
| 1 | **Tapi, anak tapir Malaya**, 6 pose | Realistik, belang dan tompok anak tapir, **tanpa baju atau topi**. Pose: (1) berdiri pandangan sisi, (2) kepala mengintai dari belakang daun, (3) tidur bergulung, (4) berjalan, (5) duduk mendongak (untuk belon arahan), (6) kepala depan kecil untuk ikon. Prompt Canva §00 sudah ada | Tapi pada setiap halaman, "Find Tapi", p4, sijil, fail bonus boneka dan topeng |
| 2 | **Haiwan cut-out seluruh badan**, tanpa latar | Mula dengan: enggang (bertenggek dan terbang), beruang madu, tapir dewasa, kongkang, kera hantu, orang utan, kancil, serindit | p38 "sedang makan", p42 haiwan di dalam lapisan, p44 enggang terbang, p36 dan p35 lebih banyak variasi |
| 3 | Lebih banyak cut-out | Harimau, ungka/siamang, ular sawa, biawak air, mentadak orkid, cicak terbang, landak, monyet belanda | Adegan cari-dan-jumpa penuh pada edisi akan datang |
| 4 | Lukis semula **kuang raya** dan **katak terbang** | Betul dari segi sains (sudah diketahui) | Kedua-duanya masuk aktiviti; "Who flies or glides?" |
| 5 | 30 ikon setem kecil | Garis ringkas, satu setiap haiwan | Pasport p46 |

Sebelum meminta lukisan baharu untuk keutamaan 2 dan 3, ada satu langkah yang lebih murah: **cuba lagi pengasingan automatik** (`ISOLATE`) dengan segi empat padam manual. Ini terutamanya untuk haiwan yang berdiri di atas tanah (kancil, landak, biawak air, anak tapir), kerana kaedah ini belum diuji untuk haiwan itu ([act_art.py](books/vol3_rainforest_animals/tools/act_art.py)). Laporan terdahulu menganggarkan kerja jadual `ISOLATE` kira-kira setengah hari. Haiwan yang memeluk pokok (harimau, kera hantu, ungka, beruang madu) memang gagal diasingkan secara automatik, jadi untuk haiwan itu lukisan baharu ialah satu-satunya jalan. Aset Nature Quest (ikon kartun berwarna, adegan padat H01–H05) tidak disyorkan untuk halaman aktiviti kerana gayanya bercanggah, dan status lesen adegan itu belum disemak.

## Empat gelombang kerja, dimulakan dengan yang tidak perlu seni

| Gelombang | Kerja | Perlu seni baharu? | Kesan |
|---|---|---|---|
| 1 (segera) | Jalur kemajuan "Stop X of 11"; nama Sprout/Explorer/Ranger dan teks p3; jalur Grown-up tip; tajuk misi; adegan untuk p36, p37, p39, p44; p38 stesen makanan; p43 petunjuk gambar; p45 reben; p40 bunga berpanduan; p41 foto koyak; p42 hutan selebar halaman | Tidak | Paling besar: setiap halaman mendapat tempat dan cerita |
| 2 | Seni Tapi → belon arahan, "Find Tapi", sijil, Tapi tidur p39 | Ya (Tapi) | Pemandu yang dijanjikan p4 akhirnya kelihatan |
| 3 | Pengasingan tambahan dan cut-out → p38, p42, p44, p36 dinaik taraf; kata rahsia RAINFOREST; pasport bergambar | Ya (cut-out) | Adegan lebih padat dan meyakinkan |
| 4 | Fail bonus: lencana untuk dipotong, permainan papan, boneka/topeng Tapi, kad juara | Ya | Nilai tambah untuk penyenaraian, di luar 50 halaman |

Pintu cetak daripada laporan terdahulu masih terpakai untuk semua gelombang. Tujuh jawapan aktiviti masih bergantung pada snippet sahaja (keluang makan buah dan madu bunga; kera hantu, kubung, tenggiling sebagai NIGHT; cicak terbang DAY; biawak air di sungai; beruang madu di kanopi dan lantai hutan) ([PRINT_CHECKS_3.2.md](books/vol3_rainforest_animals/PRINT_CHECKS_3.2.md)). Mana-mana fakta baharu (contohnya Tapi yang aktif pada waktu malam) mesti mempunyai URL sebelum menjadi jawapan, mengikut peraturan "setiap jawapan bersumber" dalam buku ini. Setiap adegan baharu juga perlu **satu cetakan ujian pada A4 dan Letter** di pencetak rumah, kerana kepadatan garis dan saiz fail (PDF semasa 9.4 MB) belum diuji. Kalau boleh, minta dua atau tiga kanak-kanak mencuba halaman draf. Itulah cara Highlights menilai "fun vs. frustration".

## Kesimpulan

Pemilik tidak perlu menukar aktiviti untuk menjadikan bahagian ini menarik. Yang perlu ditukar ialah **tempat aktiviti itu berlaku**. Jawapan, fakta yang bersumber dan kunci yang dijana daripada laporan terdahulu sudah kukuh. Kelemahannya ialah semuanya dibentangkan sebagai borang. Memindahkan tugasan yang sama ke dalam pokok ara, lantai hutan dan hutan siang/malam, lalu menyambungkannya dengan satu laluan 11 hentian, mengubah "lembaran kerja" kepada "perjalanan" hampir tanpa seni baharu. Inilah sebab gelombang pertama patut dibuat dahulu, sebelum menunggu sesiapa melukis.

Pelaburan seni yang paling berbaloi ialah Tapi, tetapi dengan syarat yang mungkin mengejutkan: **Tapi yang terlalu "comel dan bercakap" boleh mengurangkan apa yang kanak-kanak kecil pelajari**. Tapi yang realistik, yang menunjuk jalan tetapi membiarkan kotak Wild Fact mengajar, memberi kedua-duanya: watak yang disayangi dan fakta yang melekat. Keputusan yang sama juga melindungi sijil dan pasport. Kedua-duanya patut terasa seperti kenangan perjalanan, bukan upah, kerana itulah yang membuat kanak-kanak mahu membuka buku ini semula.
