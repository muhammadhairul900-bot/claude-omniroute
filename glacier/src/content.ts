// Every word on the page lives here. Items marked PLACEHOLDER are invented: replace them with the
// stall's real name, prices, hours, address and contact before publishing.

export const brand = {
  name: 'Warung Bara', // PLACEHOLDER: the stall's real name
  tagline: 'Ayam percik, dibakar atas bara arang.',
}

export const nav = [
  { key: 'home', href: '#top', label: 'Utama' },
  { key: 'menu', href: '#menu', label: 'Menu' },
  { key: 'hours', href: '#waktu', label: 'Waktu buka' },
  { key: 'place', href: '#lokasi', label: 'Lokasi' },
] as const

export const story = {
  eyebrow: 'Kisah kami',
  title: ['Bukan dipanggang.', 'Dibakar.'],
  serifWord: 'Dibakar.',
  body:
    'Ayam percik datang dari Pantai Timur: ayam diperap, dicucuk pada buluh, dibakar atas bara arang, kemudian disiram kuah percik berulang kali sehingga santan dan rempahnya melekat, berkilat dan sedikit hangus di tepi. Kami buat dengan cara yang sama, satu per satu, setiap hari.',
  facts: [
    { k: 'Bahan bakar', v: 'Arang kayu' },
    { k: 'Kuah', v: 'Santan, cili, serai' },
    { k: 'Siraman', v: 'Berulang kali' },
  ],
}

// The scroll moment: four steps from the coals to the plate.
export const process = {
  eyebrow: 'Dari bara ke pinggan',
  title: 'Empat langkah, satu garis',
  readoutLabel: 'Masa atas bara',
  minutesOnCoals: 40, // PLACEHOLDER: the real grilling time, in minutes
  steps: [
    { n: '01', title: 'Perap', body: 'Ayam diperap semalaman dengan kunyit, bawang dan garam supaya rasa masuk sampai ke tulang.' },
    { n: '02', title: 'Bakar', body: 'Dicucuk pada buluh dan dibakar perlahan atas bara arang yang merah, bukan api yang marak.' },
    { n: '03', title: 'Siram percik', body: 'Kuah percik santan berempah disapu dan disiram berulang kali sehingga melekat dan berkilat.' },
    { n: '04', title: 'Hidang', body: 'Diangkat panas dari bara, dihidang dengan nasi dan kuah percik lebih di tepi.' },
  ],
}

export const menu = {
  eyebrow: 'Menu',
  title: 'Pilih ayam anda',
  note: 'Harga akan dikemas kini.', // PLACEHOLDER note: remove once real prices are in
  items: [
    { name: 'Ayam Percik', size: 'Suku ayam', desc: 'Peha dan dada, dibakar atas bara dan disiram kuah percik.', price: 'RM —' },
    { name: 'Ayam Percik', size: 'Separuh ekor', desc: 'Untuk yang betul-betul lapar, atau untuk berkongsi berdua.', price: 'RM —' },
    { name: 'Nasi + Ayam Percik', size: 'Set', desc: 'Nasi panas, suku ayam percik, ulam dan sambal.', price: 'RM —' },
    { name: 'Set Keluarga', size: 'Seekor ayam', desc: 'Seekor ayam percik penuh dengan nasi untuk empat orang.', price: 'RM —' },
  ],
}

export const visit = {
  eyebrow: 'Datang makan',
  title: 'Waktu & lokasi',
  hours: [
    // PLACEHOLDER: real opening hours
    { d: 'Isnin – Khamis', t: '5.00 ptg – 11.00 mlm' },
    { d: 'Jumaat', t: 'Tutup' },
    { d: 'Sabtu – Ahad', t: '4.00 ptg – 11.00 mlm' },
  ],
  address: ['Alamat warung', 'Bandar, Negeri'], // PLACEHOLDER: real address
  mapHref: '#', // PLACEHOLDER: Google Maps link
  orderLabel: 'Tempah melalui WhatsApp',
  orderHref: '#', // PLACEHOLDER: https://wa.me/<number>
}

export const footer = {
  wordmark: 'Ayam Percik',
  line: 'Dibakar atas bara arang. Disiram sehingga berkilat.',
  copyright: `© ${new Date().getFullYear()} Warung Bara`, // PLACEHOLDER name
}
