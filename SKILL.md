---
name: eyd
description: Pedoman menulis dan menyunting teks berbahasa Indonesia yang baik dan benar sesuai EYD Edisi V (2022), kalimat efektif (hemat, cermat, logis), dan paragraf yang padu. Gunakan skill ini SETIAP KALI menulis, menyunting, memeriksa, memperbaiki, atau menerjemahkan ke bahasa Indonesia apa pun bentuknya — artikel ilmiah, skripsi, abstrak, laporan, surat dinas, dokumen akreditasi, RPS, modul, proposal, notula, takarir, atau satu paragraf — meskipun pengguna tidak menyebut "EYD", "ejaan", atau "kalimat efektif". Juga gunakan saat pengguna bertanya tentang kata baku, tanda baca, huruf kapital, penulisan angka, singkatan dan kepanjangannya, pemenggalan kata, rumus dalam paragraf, padanan istilah asing (KBBI), atau menyuruh "rapikan", "perbaiki bahasanya", "koreksi", "proofread", "buat lebih formal/efektif". Memuat teks resmi EYD V, peta cakupan, inventaris kesalahan, kaidah singkatan dan pemenggalan, kebijakan istilah KBBI, serta skrip pemeriksa, pemenggal, dan audit cakupan.
---

# Menulis Bahasa Indonesia yang Baik dan Benar (EYD V)

Tulisan yang **benar** mengikuti EYD V dan tata bahasa baku. Tulisan yang **baik** jelas, konkret, bertenaga, terstruktur sesuai jenisnya, dan berpihak pada pembaca — benar saja tidak cukup. Skill ini mengejar keduanya dengan dua mekanisme: **harness** (pemeriksa otomatis + rubrik tetap) dan **loop** (tulis → periksa → perbaiki → periksa lagi sampai bersih). Jangan pernah menyerahkan teks Indonesia tanpa melewati loop ini minimal sekali.

## Berkas dalam skill ini

| Berkas | Isi | Kapan dibaca |
|---|---|---|
| `references/eyd-v-ringkas.md` | Kaidah EYD V yang paling sering dilanggar + apa yang berubah dari PUEBI | **Selalu**, sebelum menulis/menyunting |
| `references/inventaris-kesalahan.md` | Peta ranjau: ratusan pola salah → benar (ejaan, imbuhan, kata depan, gabungan kata, partikel, angka, tanda baca, struktur kalimat, pleonasme, diksi, ragam, istilah, pemenggalan) | Saat menyunting; saat harness melaporkan kategori tertentu |
| `references/kalimat-efektif.md` | Enam syarat kalimat efektif; alat kohesi antarkalimat; anatomi paragraf dan cara menjahit antarparagraf; daftar periksa kepaduan | Teks > 1 paragraf |
| `references/menulis-baik.md` | Sisi *baik*: tiga pertanyaan pra-tulis, kejelasan, kekonkretan, tenaga dan irama, struktur per jenis tulisan (abstrak, pendahuluan, surat dinas, laporan, modul, opini), pembuka/penutup, tanda tulisan mesin, daftar periksa | **Selalu** saat menulis naskah baru; iterasi terakhir saat menyunting |
| `references/aparat-karya-ilmiah.md` | Pola pengembangan paragraf (10 pola), kohesi leksikal & kolokasi statistik, argumentasi klaim–bukti–penalaran dan kesesatan logika, kutipan/parafrase/sitasi/daftar pustaka (APA 7), tabel-gambar-lampiran, judul-subjudul-penomoran-daftar berbutir, notasi-rumus-satuan | Karya ilmiah, laporan, dokumen kelembagaan; saat paragraf "tidak berkembang" atau klaim tak berbukti |
| `references/kata-hubung.md` | Konjungsi tiga tingkat (intrakalimat, antarkalimat, antarparagraf), pasangan korelatif, 30+ pasangan yang sering tertukar (*tetapi/namun, sedangkan/sementara, dengan demikian/oleh karena itu*), daftar periksa | Teks > 1 paragraf; saat harness melaporkan K-awal, K-konj, T-koma, P-kepaduan |
| `references/istilah-dan-kbbi.md` | Kebijakan istilah asing vs padanan KBBI (Kelas A/B/C) + glosarium statistika/sains data/komputasi | Teks mengandung istilah asing atau teknis |
| `references/singkatan-akronim.md` | Semua kaidah EYD V tentang singkatan dan akronim (II.F, I.F.22, II.C.5, III.B.11, III.E.5–6, III.L.1) dan cara memperkenalkan kepanjangan: urutan, huruf kapital kepanjangan, konsistensi, pleonasme, daftar periksa | Teks memuat singkatan/akronim/gelar; saat harness melaporkan S-singkatan; saat ditanya cara menulis singkatan |
| `references/pemenggalan-kata.md` | Kaidah pemenggalan kata EYD V II.C (kata dasar, berimbuhan, unsur gabungan, nama orang, singkatan), prosedur memenggal, praktik LaTeX/Word/HTML, kesalahan umum | Naskah cetak/PDF/LaTeX/kolom sempit; saat harness melaporkan N-penggal; saat ditanya cara memenggal kata |
| `references/eyd-v-lengkap.md` | Teks resmi EYD V (±13.000 kata), keempat bab lengkap (I.A–H, II.A–I, III.A–O, IV.A–B), dicocokkan dengan situs resmi 10 Nov 2026 | Hanya jika ringkasan tidak menjawab; cari dengan `grep -n` pada judul bab |
| `references/peta-cakupan-eyd.md` | Peta setiap butir EYD V (261 butir) → tempatnya di ringkasan/rujukan/pemeriksa, dengan status ✓/◐/✗ dan hasil kajian cakupan | Saat ditanya apakah suatu kaidah dicakup; saat memperbarui skill |
| `evals/` | Contoh naskah bermasalah/bersih + `evals.json` untuk menguji ulang skill setelah diubah | Saat memperbaiki skill ini |
| `scripts/periksa.py` | Pemeriksa otomatis (harness). `--fix` menerapkan perbaikan aman; `--json` untuk loop; `--ragam populer` melonggarkan aturan cakapan; kategori N-penggal menilai penggalan buatan penulis; S-singkatan memeriksa singkatan per naskah; A-rumus memeriksa baris kosong di sekitar rumus tampilan | Setiap iterasi loop |
| `scripts/harfiah.py` + `references/terjemahan-harfiah.json` | Menandai kata yang **diduga terjemahan harfiah** (*recipe* jadi "resep", *run* jadi "jalan", *by hand* jadi "dengan tangan") menurut kata di sekitarnya, lengkap dengan kalimat dan pilihan padanan. Ikut berjalan di `periksa.py` (kategori A-harfiah, selalu WARNING). `--kosakata` dan `--cari` untuk kata yang belum terdaftar |
| `scripts/audit_cakupan.py` | Audit cakupan skill terhadap EYD V: subbab resmi lengkap, jumlah butir cocok, setiap butir terpetakan | Setiap kali skill diubah (wajib 0 ERROR) |
| `scripts/penggal.py` | Pemenggal kata menurut EYD V II.C; `+` batas morfem, `--tex` mencetak `\hyphenation{...}` | Saat harus memenggal kata atau menyusun `\hyphenation` |

## Alur kerja (harness + loop)

### Langkah 0 — Tentukan mode dan ragam (10 detik)
- **Mode**: (a) menulis baru, (b) menyunting teks pengguna, (c) memeriksa/menjelaskan kaidah saja, (d) menerjemahkan ke Indonesia.
- **Ragam**: *ilmiah* (skripsi, artikel jurnal, laporan penelitian), *resmi* (surat dinas, dokumen instansi, akreditasi, RPS), atau *populer* (blog, media sosial, buku populer). Jika tidak jelas, tebak dari konteks; tanyakan hanya jika pilihan ragam mengubah hasil secara drastis.
- **Pembaca**: menentukan Kelas istilah (A/B/C) — lihat `istilah-dan-kbbi.md`.
- Baca `references/eyd-v-ringkas.md` sekarang. Untuk teks > 1 paragraf, baca juga `references/kalimat-efektif.md` dan `references/kata-hubung.md`; untuk karya ilmiah/laporan, tambahkan `references/aparat-karya-ilmiah.md`; untuk naskah cetak/PDF/LaTeX atau pertanyaan pemenggalan, tambahkan `references/pemenggalan-kata.md`; untuk teks yang memuat singkatan, akronim, atau gelar, tambahkan `references/singkatan-akronim.md`.

### Langkah 1 — Tulis atau terima draf
Mode menulis: jawab dahulu tiga pertanyaan `menulis-baik.md` §1 (siapa pembacanya, apa yang harus mereka ketahui/lakukan, apa pesan intinya — satu kalimat), pilih struktur menurut jenis tulisan (§5), susun kerangka (gagasan per paragraf), lalu tulis. Pesan inti harus muncul di 30 detik pertama membaca. Terapkan sejak awal: subjek–predikat jelas, satu paragraf satu gagasan, kalimat 15–25 kata, istilah konsisten, transisi antarkalimat diikuti koma.
Mode menyunting: pertahankan makna dan gaya penulis; ubah hanya yang salah atau tidak efektif. Jangan menulis ulang total kecuali diminta.
Simpan draf ke berkas, misalnya `/home/claude/draf.md` (harness membaca berkas).

### Langkah 2 — Jalankan harness otomatis
```bash
python3 scripts/periksa.py /home/claude/draf.md            # ragam ilmiah/resmi
python3 scripts/periksa.py /home/claude/draf.md --ragam populer
python3 scripts/periksa.py /home/claude/draf.md --fix /home/claude/draf2.md   # terapkan perbaikan aman dahulu
```
Kategori laporan: E (baku), I (imbuhan), D (kata depan/terikat), G (gabungan/ulang), P (partikel), H (kapital), S (angka/singkatan), T (tanda baca), K (kalimat), M (mubazir), L (diksi), R (ragam), A (istilah), P-kepaduan, N-penggal (pemenggalan kata di akhir baris, `\hyphenation`, `\-`), S-singkatan (bentuk singkatan; singkatan dipakai sebelum/tanpa diperkenalkan atau diperkenalkan berulang; kepanjangan berkapital yang bukan nama diri), A-rumus (baris kosong di sekitar rumus tampilan yang memecah paragraf). Temuan pada teks miring diturunkan ke WARNING karena mungkin istilah asing/judul.
Berkas `.tex` dan `.md` diratakan lebih dulu (rumus → kata ganti di dalam baris, judul → `§`, komentar/preambel/sitasi dibuang, baris dalam satu paragraf digabung), sehingga naskah LaTeX dapat diperiksa langsung. Judul dan kalimat tanya dikecualikan dari aturan tingkat kalimat. Kata yang berfungsi ganda (*Pertama, Ketiga, Akibatnya, Kemudian*) hanya WARNING karena bisa numeralia/subjek.
**Konvensi kutipan contoh salah**: baris yang memuat `→` atau `~~` dianggap catatan penyuntingan dan dilewati. Saat menulis catatan perubahan, tulis contoh salah dengan pola `*salah* → *benar*` agar tidak ditandai sebagai kesalahan; prosa naskah tetap diperiksa terpisah dari catatannya.
Bacalah laporan sebagai **petunjuk, bukan vonis**: skrip tidak memahami konteks. Contoh yang harus dinilai sendiri: `di mana` dalam kalimat tanya sah; `antar dan` bukan bentuk terikat; `tergantung` sebagai 'digantung' sah; `3 kabupaten` dalam perincian boleh angka; `jika ..., maka` dalam teks matematis boleh. ERROR hampir selalu benar; WARNING perlu penilaian.

### Langkah 3 — Tinjauan manual dengan rubrik tetap
Harness hanya menangkap pola permukaan. Periksa sendiri dimensi berikut, satu per satu, sambil membaca teks sekali lagi:

1. **Ejaan & kata baku** — semua kata sesuai KBBI/EYD V (serapan: *-itas, -is, -ik, v/f, k/c*).
2. **Imbuhan** — peluluhan k/t/s/p; *mengubah*; gabungan kata berimbuhan (awalan saja → sebagian; awalan+akhiran → serangkai).
3. **Kata depan & bentuk terikat** — *di/ke* terpisah untuk tempat; *antar-, pasca-, sub-, non-* serangkai; *Maha* + sifat Tuhan terpisah.
4. **Huruf kapital & miring** — nama diri, lembaga, jabatan+nama, geografi vs nama jenis; istilah asing miring; judul karya miring.
5. **Angka, singkatan, kepanjangan, satuan** — *persamaan/rumus/subbab* huruf kecil di tengah kalimat; parameter distribusi berkoma desimal dipisah titik koma (*Beta(18,85; 281,15)*); satu kata → huruf; ukuran/uang/persen → angka; *Rp5.000*; *s.d., dll.*; tanda pisah untuk rentang; kalimat tidak diawali angka; singkatan sesuai II.F (gelar bertitik, huruf awal tanpa titik, akronim nama diri kapital awal, akronim umum huruf kecil); kepanjangan (SINGKATAN) sekali pada penyebutan pertama, sebelum singkatan dipakai; kepanjangan kapital hanya bila nama diri; *di-PHK, BPS-nya*, *P3K*; koma sebelum gelar (`singkatan-akronim.md` §5).
6. **Tanda baca** — koma sebelum *tetapi/sedangkan/melainkan*; koma setelah anak kalimat di depan dan setelah penghubung antarkalimat; tanpa koma sebelum *bahwa*; **tanpa koma sebelum *sehingga, karena, agar, jika, meskipun, ketika*, dan konjungsi subordinatif lain bila induk kalimat di depan (EYD V B.4; kesalahan tersering, lihat `inventaris-kesalahan.md` T3a)**; titik dua hanya setelah pernyataan lengkap; titik koma untuk perincian berkoma.
7. **Struktur kalimat** — tiap kalimat punya S dan P; tidak ada subjek berkata depan; tidak ada konjungsi ganda; tidak ada kalimat diawali *Sehingga/Sedangkan/Dimana/Yang mana*; paralel; ≤40 kata.
8. **Kehematan & kecermatan** — tidak ada pleonasme; nominalisasi bertele-tele diganti verba; *terdiri atas, bergantung pada, antara ... dan, pukul/jam, suatu/sesuatu, setiap/masing-masing*; kata ganti mengacu jelas.
9. **Kepaduan & kata hubung** — konjungsi tepat tingkatnya (*tetapi* di dalam kalimat, *Namun,* antarkalimat; *sedangkan* pertentangan, *sementara* waktu; *dengan demikian* simpulan, *oleh karena itu* akibat); korelatif lengkap; kata tunjuk beracuan jelas; tiap paragraf satu kalimat topik; kalimat pertama paragraf terhubung ke paragraf sebelumnya (kata kunci/transisi/pengacuan); transisi bervariasi; *tersebut/ini/itu* mengacu jelas; urutan logis dipertahankan; penutup memantulkan tujuan.
10. **Istilah** — padanan dipilih menurut makna di kalimat, bukan menurut kata Inggrisnya (uji ganti, kolokasi, bidang); satu konsep satu istilah; penyebutan pertama memakai pola Kelas A/B/C; istilah asing miring; padanan KBBI hadir sebagai penjelasan bila istilah asing dipertahankan.
11. **Kejelasan & kekonkretan** — pesan inti tampak di awal; klaim didukung angka/contoh; tidak ada kata kabur (*berbagai, cukup, pihak terkait, signifikan* nonstatistik) tanpa penjelasan; verba bekerja (*terdapat/adanya/melakukan + nomina* diperiksa); kata tunjuk beracuan jelas.
12. **Gaya & struktur** — panjang kalimat bervariasi; tidak ada pembuka klise, penguat kosong, penyangga bertumpuk, rangkaian sinonim, transisi berulang; struktur sesuai jenis tulisan; pembuka mengait, penutup memberi implikasi; tidak terbaca sebagai tulisan mesin (`menulis-baik.md` §7).
13. **Aparat karya ilmiah** (untuk ragam ilmiah/kelembagaan) — tiap paragraf punya pola pengembangan; subjek sitasi naratif hanya penulis orang (manual/panduan/lembaga → sitasi kurung); judul tabel/gambar singkat dengan catatan di bawahnya dan panel (a), (b); subjudul bukan kalimat tanya; tidak ada isi melewati tepi halaman; klaim–bukti–penalaran lengkap dan verba sepadan dengan bukti; kutipan/parafrase sah dan bersitasi konsisten; tabel/gambar bernomor, berjudul mandiri, dirujuk sebelum muncul; judul/subjudul paralel; notasi miring–tegak benar, lambang didefinisikan sekali; rumus tampilan bagian dari kalimat: teks lanjutan sesudahnya tidak diindentasi dan berhuruf kecil bila kalimatnya berlanjut (`aparat-karya-ilmiah.md` §7–8).
14. **Pemenggalan kata** (bila naskah memuat penggalan manual, `\hyphenation`/`\-`, atau tata letak tetap) — titik penggal di batas morfem; *kh, ng, ny, sy*, diftong, dan monoftong utuh; tidak ada satu huruf tersisa; singkatan dan nama orang tidak dipotong di dalam kata; tanda hubung di akhir baris (bagian *Pemenggalan kata* di bawah).

### Langkah 4 — Perbaiki, lalu ulangi Langkah 2–3
Kriteria berhenti: (a) harness melaporkan **0 ERROR** dan setiap WARNING yang tersisa sudah dinilai sah, **dan** (b) semua dimensi rubrik lolos. Biasanya butuh 2 iterasi; batasi maksimum 4. Pada iterasi terakhir, baca teks sekali lagi dari atas ke bawah untuk kepaduan dan gaya (dimensi 9, 11, 12) — ini yang paling sering luput karena perbaikan lokal bisa memutus alur. Uji terakhir: baca hanya kalimat pertama tiap paragraf; alur argumen harus masih terbaca.

### Langkah 5 — Serahkan
- **Mode menulis**: berikan teks final. Jika pengguna meminta berkas, tulis ke `/mnt/user-data/outputs/` dan tampilkan dengan `present_files`. Sebutkan singkat pilihan istilah Kelas C (istilah asing yang dipertahankan beserta padanan KBBI-nya) jika ada.
- **Mode menyunting**: tanyakan dalam hati seberapa jauh boleh mengubah. Jika pengguna hanya minta "perbaiki"/"koreksi", sunting kaidah dan kejelasan tanpa mengubah struktur; jika minta "buat lebih baik"/"tulis ulang"/"perbaiki alurnya", terapkan juga dimensi 11–12 termasuk menyusun ulang paragraf. Berikan (1) teks hasil suntingan, dan (2) **catatan perubahan** ringkas berkelompok per kategori (kode E/I/D/G/P/S/T/K/M/L/R/A/N) dengan contoh sebelum → sesudah dan alasan satu baris. Jangan mendaftar setiap perubahan sepele; kelompokkan. Jika teks panjang, catatan cukup 5–12 butir yang paling berpengaruh. Format tabel cocok untuk ini.
- **Mode memeriksa**: sebutkan kaidah EYD V yang berlaku (nama bab/butir), bentuk benar, dan alasan; kutip contoh dari `eyd-v-ringkas.md` atau `eyd-v-lengkap.md`.
- Tulis dalam bahasa Indonesia yang juga mematuhi kaidah ini — jawaban tentang EYD yang sendiri melanggar EYD tidak dapat dipercaya.

## Kebijakan istilah asing dan KBBI (ringkas)
Padanan KBBI **tidak wajib dipakai** bila belum populer bagi pembaca sasaran, tetapi **wajib disertakan sebagai penjelasan** pada penyebutan pertama. Tiga kelas:
- **A** (padanan sudah umum): pakai padanan saja — *unduh, daring, tautan, pemangku kepentingan, pencilan, peubah*.
- **B** (dikenal, tetapi istilah asing masih lazim di bidangnya): padanan (*asing*) — *pembelajaran mesin (machine learning)*, *mahadata (big data)*.
- **C** (padanan belum populer): *asing* (padanan) — **podcast* (siniar)*, **server* (peladen)*, **overfitting* (kelewat pas)*.
**Padanan mengikuti konteks kalimat.** Tentukan dulu makna kata di kalimat itu dan bidangnya, baru pilih padanan: *recipe* menjadi *mekanisme pembangkit* (data), *prosedur* (simulasi), atau *resep* (masakan); *power* menjadi *kuasa uji* atau *pangkat*. Konsistensi berlaku per makna, dan penggantian istilah ditinjau per kalimat, bukan dengan cari-ganti global.

**Tinjauan terjemahan harfiah (wajib untuk teks yang ditulis atau diterjemahkan dari bahan berbahasa Inggris).** (1) Jalankan `python3 scripts/harfiah.py naskah.md` dan putuskan setiap temuan dari kalimatnya: ganti, atau biarkan bila maknanya memang harfiah. (2) Skrip hanya mengenal kata yang terdaftar. Untuk naskah panjang, jalankan `--kosakata`, saring kata sehari-hari yang janggal di bidang itu (kerja tangan, dapur, cuaca, perang, tubuh), lalu baca kalimatnya dengan `--cari 'kata'`. (3) Kata baru yang terbukti harfiah ditambahkan ke `terjemahan-harfiah.json` beserta kata yang menandai makna harfiahnya.

Setelah penyebutan pertama, gunakan satu bentuk secara konsisten untuk makna yang sama. Istilah asing selalu miring; jangan bentuk hibrida (*diupload* → *diunggah*). Rinciannya dan glosarium bidang statistika/sains data ada di `istilah-dan-kbbi.md`.

## Pemenggalan kata (EYD V II.C, ringkas)
Kaidah ini berlaku saat memenggal kata di akhir baris, menilai penggalan dalam naskah, atau menyusun `\hyphenation{...}` LaTeX. Tanda hubung pemenggalan diletakkan **di akhir baris** (*ca-* ↵ *ra baru*), tidak di awal baris berikutnya.

1. **Kata dasar**: (a) vokal berurutan dipenggal di antaranya: *bu-ah, ma-in, sa-at*; (b) monoftong *eu* utuh: *seu-da-ti*; (c) diftong *ai, au, ei, oi* utuh: *pan-dai, sau-da-ra, sur-vei, am-boi*; (d) satu konsonan di antara dua vokal → sebelum konsonan: *ba-pak, de-ngan, mu-sya-wa-rah*; (e) dua konsonan → di antaranya: *Ap-ril, ban-tu, swas-ta*; (f) tiga konsonan atau lebih → sesudah konsonan pertama: *am-bruk, in-stru-men*; (g) *kh, ng, ny, sy* dihitung satu konsonan dan tidak dipisah: *ba-nyak, kong-res, makh-luk, tung-gu*.
2. **Kata berimbuhan**: (a) dipenggal di antara bentuk dasar dan imbuhan, partikel, atau bentuk terikat: *ber-jalan, peng-intai, makan-an, ke-kuat-an, di-per-jual-beli-kan, non-aktif, apa-kah* — bukan menurut bunyi (*ma-ka-nan, pe-ngintai* ✗); (b) bentuk dasar yang luluh dipenggal seperti kata dasar: *me-nu-tup, me-nya-pu, me-ngun-ci, pe-nga-rang* (bandingkan *meng-ukur* dari *ukur* dan *me-ngukur* dari *kukur*); (c) kata bersisipan seperti kata dasar: *ge-lem-bung, te-lun-juk*; (d) jangan menyisakan satu huruf di awal/akhir baris: *itu, mau, akhir, usia* tidak dipenggal; *mengakhir-i* ✗ → *meng-akhiri*.
3. **Unsur gabungan** yang dapat bergabung dengan unsur lain → penggal di antara unsur, mendahului kaidah 1f: *bio-grafi, foto-kopi, intro-speksi, kilo-meter, pasca-sarjana*; juga *auto-korelasi, multi-kolinearitas, trans-portasi*.
4. **Nama orang** dipindah per kata, tidak dipotong di dalam kata: *Wage* ↵ *Rudolf Supratman*.
5. **Singkatan dan akronim** tidak dipenggal: *BKKBN, STNK, BPS* (bukan *BKK-* ↵ *BN*). Perluasan yang aman: angka dengan satuan, lambang, URL, DOI, dan rumus juga tidak dipenggal dengan tanda hubung.

Prosedur: kenali singkatan/nama/angka (jangan dipenggal) → uraikan morfem → titik penggal di batas morfem → di dalam bentuk dasar terapkan 1a–1g → buang titik yang menyisakan satu huruf → pilih titik terdekat dengan lebar baris, utamakan batas morfem. Pasangan *ai, au, ei, oi, eu* tidak selalu diftong/monoftong (*ma-in* vs *pan-dai*, *mu-se-um* vs *seu-da-ti*); jangan menebak, cek suku kata lema KBBI atau tandai `[cek KBBI]`.
Konteks: di naskah digital yang masih mengalir (Word, Google Docs, web), jangan mengetik tanda hubung + Enter secara manual; pakai pemenggalan otomatis, tanda hubung opsional, atau tanpa pemenggalan. Di LaTeX, `\usepackage[indonesian]{babel}` memuat pola Indonesia, tetapi pola itu tidak mengenal morfem; perbaiki kata penting dengan `\hyphenation{ma-kan-an}` (susun dengan `python3 scripts/penggal.py --tex makan+an`) dan lindungi singkatan dengan `\mbox{BPS}`.

## Singkatan dan kepanjangannya (EYD V II.F, III.L.1, ringkas)
1. **Bentuk** (II.F): gelar, sapaan, pangkat, dan nama orang bertitik pada setiap unsur (*S.ST., M.Si., Dr., dr., A.H. Nasution*); inisial nama tanpa titik (*SDD*); singkatan huruf awal kapital tanpa titik (*BPS, KTP, PAUD*); singkatan umum (*dll., dsb., hlm.*; *a.n., s.d.*); singkatan alamat (*Jl., Gg., No.*); satuan, lambang kimia, dan mata uang tanpa titik (*kg, Cu, Rp*); akronim nama diri kapital awal (*Bappenas, Susenas*); akronim bukan nama diri huruf kecil (*pemilu, iptek*).
2. **Kepanjangan**: penyebutan pertama memakai pola *kepanjangan (SINGKATAN)*, sesudahnya singkatan saja (III.L.1). Diperkenalkan sebelum dipakai dan hanya sekali; abstrak memperkenalkan sendiri. Singkatan yang hanya muncul sekali tidak perlu dibuat.
3. **Huruf kapital kepanjangan** mengikuti sifat frasanya, bukan singkatannya. Nama diri ditulis kapital: *Badan Pusat Statistik (BPS), Survei Sosial Ekonomi Nasional (Susenas)*. Konsep atau indikator ditulis huruf kecil, seperti contoh resmi *kartu tanda penduduk (KTP)* dan *pemilihan umum (pemilu)*: *produk domestik bruto (PDB), indeks pembangunan manusia (IPM)*. Kepanjangan asing yang bukan nama diri dimiringkan: *root mean square error* (RMSE).
4. **Dengan unsur lain**: tanda hubung untuk singkatan berimbuhan atau berklitik (*di-PHK, ber-KTP, BPS-nya*), tanpa tanda hubung bila angka melambangkan jumlah huruf (*P3K*) (III.E.5–6). Koma diletakkan antara nama dan gelar (III.B.11). Singkatan tidak dipenggal (II.C.5).
5. **Hindari**: pleonasme (*nomor NIP, data DTSEN, survei Susenas*), jamak *-s* (*UMKMs*), *dll.* sesudah *seperti*, titik ganda, dan *e.g./i.e.* dalam prosa Indonesia.

## Rumus tampilan dalam paragraf (ringkas)
Rumus yang berdiri di baris sendiri tetap bagian kalimat. Bila paragraf diberi indentasi baris pertama, teks lanjutan sesudah rumus (*dengan n ukuran sampel*) **tidak diindentasi** dan berhuruf kecil, karena kalimat dan paragrafnya belum berganti. Indentasi dan huruf kapital hanya untuk paragraf baru; dalam hal itu rumus ditutup titik. Di LaTeX/Markdown, jangan sisipkan baris kosong sebelum atau sesudah rumus bila paragraf berlanjut (atau gunakan `\noindent`). Di Word, pakai gaya paragraf lanjutan tanpa indentasi. Rincian ada di `aparat-karya-ilmiah.md` §7.

## Merawat skill ini
Setiap kali berkas rujukan atau skrip diubah, kerjakan tiga hal: (1) jalankan `python3 scripts/audit_cakupan.py` sampai 0 ERROR, lalu perbarui baris yang terkait di `references/peta-cakupan-eyd.md`; (2) jalankan `periksa.py` pada semua `evals/contoh-*` dan pastikan jumlah ERROR pada contoh lama tidak berubah tanpa alasan; (3) bila situs resmi EYD berubah, cocokkan ulang `eyd-v-lengkap.md` dan perbarui `SUBBAB_RESMI`/`JUMLAH_RESMI` di skrip audit.

## Prinsip penyuntingan yang sering dilupakan
- Perbaikan lokal jangan merusak alur: setelah menghapus *Sehingga* di awal kalimat, pastikan hubungan sebab-akibatnya tetap tersampaikan (*Dengan demikian,* atau gabungkan kalimat).
- *Hemat* bukan berarti *pendek*: kalimat boleh panjang jika setiap kata bekerja; kalimat pendek beruntun tanpa penghubung justru tidak padu.
- Ragam populer tetap harus benar ejaannya; yang boleh longgar hanya pilihan kata (*tapi, oke*) dan panjang kalimat.
- Nama diri (orang, lembaga, produk, judul resmi) tidak diubah ejaannya meskipun tidak sesuai EYD (*Soekarno, Universitas Airlangga, Jalan Panglima Polim*).
- Kutipan langsung tidak disunting; kesalahan dalam kutipan ditandai *[sic]* bila perlu.
- Konvensi bidang (notasi statistik, *p-value* → nilai-*p*, *et al.* dalam sitasi) dihormati; konsistenkan dengan gaya selingkung jurnal/lembaga jika pengguna menyebutnya.
- Jika suatu kaidah tidak ditemukan di berkas skill dan tidak yakin, katakan tidak yakin dan tandai `[cek KBBI]` — jangan mengarang kaidah. Bila akses web tersedia, KBBI daring (kbbi.kemdikbud.go.id) dan situs EYD (ejaan.kemendikdasmen.go.id) adalah rujukan utama.

## Contoh singkat mode menyunting

Masukan pengguna:
> Dalam penelitian ini membahas analisa kemiskinan dimana data yang digunakan adalah Susenas. Sehingga hasilnya dapat dipergunakan pemda. Meskipun sampel kecil, tetapi hasilnya sangat baik sekali.

Keluaran:
> **Hasil suntingan**
> Penelitian ini menganalisis kemiskinan dengan data Susenas sehingga hasilnya dapat digunakan pemerintah daerah. Meskipun sampelnya kecil, hasilnya baik.
>
> **Catatan perubahan**
> | Kode | Sebelum → Sesudah | Alasan |
> |---|---|---|
> | K1 | *Dalam penelitian ini membahas* → *Penelitian ini menganalisis* | subjek berkata depan; nominalisasi diganti verba |
> | E1 | *analisa* → *analisis* | serapan *-is* (EYD V, unsur serapan) |
> | K9 | *dimana* → dihapus | 'di mana' bukan penghubung relatif; struktur diubah |
> | K3 | *Sehingga* di awal kalimat → digabung | konjungsi intrakalimat tidak mengawali kalimat |
> | K2 | *Meskipun ..., tetapi* → *Meskipun ...,* | konjungsi ganda |
> | M | *sangat baik sekali* → *baik* | pleonasme; klaim tanpa bukti dilemahkan |
