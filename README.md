# eyd — Skill Claude untuk Menulis Bahasa Indonesia yang Baik dan Benar

Skill ini memandu Claude menulis dan menyunting teks berbahasa Indonesia sesuai **Ejaan Bahasa Indonesia yang Disempurnakan Edisi V (EYD V, 2022)**, dengan kalimat efektif dan paragraf padu. Skill ini dibangun untuk kebutuhan penulisan akademik dan kedinasan (artikel jurnal, skripsi/tesis, laporan, dokumen akreditasi, surat dinas, modul ajar), tetapi juga berlaku untuk tulisan populer.

Skill ini membedakan tulisan yang **benar** (kaidah EYD V dan tata bahasa) dari tulisan yang **baik** (jelas, konkret, bertenaga, terstruktur sesuai jenisnya, berpihak pada pembaca), dan mengejar keduanya. Dua hal yang membedakannya dari sekadar "daftar kaidah":

- **Harness**: skrip pemeriksa otomatis (`scripts/periksa.py`) yang mendeteksi ratusan pola kesalahan secara deterministik, ditambah rubrik tinjauan sepuluh dimensi.
- **Loop**: alur kerja tulis → periksa → perbaiki → periksa lagi sampai laporan bersih dan rubrik lolos. Claude tidak menyerahkan teks sebelum melewati loop ini.

## Isi repositori

```
eyd/
├── SKILL.md                         # alur kerja, rubrik, kebijakan istilah, format keluaran
├── references/
│   ├── eyd-v-lengkap.md             # teks resmi EYD V (4 bab lengkap) dari ejaan.kemendikdasmen.go.id
│   ├── peta-cakupan-eyd.md          # 261 butir EYD V → tempatnya di skill (✓/◐/✗) + hasil kajian
│   ├── singkatan-akronim.md         # singkatan, akronim, dan kepanjangannya (EYD V + praktik ilmiah)
│   ├── eyd-v-ringkas.md             # kaidah yang paling sering dilanggar + perubahan dari PUEBI
│   ├── inventaris-kesalahan.md      # ±400 pola salah → benar dalam 13 kategori
│   ├── pemenggalan-kata.md          # kaidah pemenggalan kata EYD V II.C, prosedur, LaTeX/Word/HTML
│   ├── kalimat-efektif.md           # kalimat efektif, kohesi antarkalimat, koherensi antarparagraf
│   ├── kata-hubung.md               # konjungsi tiga tingkat, korelatif, pasangan yang sering tertukar
│   ├── menulis-baik.md              # sisi 'baik': kejelasan, kekonkretan, gaya, struktur per jenis tulisan
│   ├── aparat-karya-ilmiah.md       # pola paragraf, argumentasi, kutipan/sitasi, tabel-gambar, judul, notasi
│   └── istilah-dan-kbbi.md          # kebijakan istilah asing vs padanan KBBI + glosarium sains data
├── scripts/
│   ├── harfiah.py                   # penanda terjemahan harfiah menurut konteks kalimat
│   ├── periksa.py                   # pemeriksa otomatis (Python 3, tanpa dependensi)
│   ├── penggal.py                   # pemenggal kata EYD V + keluaran \hyphenation{} untuk LaTeX
│   └── audit_cakupan.py             # audit kelengkapan skill terhadap butir EYD V
└── evals/
    ├── evals.json                   # kasus uji untuk regresi skill
    ├── contoh-bermasalah.md         # harus menghasilkan banyak temuan
    ├── contoh-bersih.md             # harus 0 temuan
    ├── contoh-kapital-istilah.md
    ├── contoh-konjungsi.md
    ├── contoh-gaya.md
    ├── contoh-latex.tex
    ├── contoh-penggalan.md          # pemenggalan salah di akhir baris
    ├── contoh-penggalan.tex         # \hyphenation dan \- yang salah
    ├── contoh-singkatan.md          # singkatan dan kepanjangan yang salah (eval 13)
    └── contoh-rumus.tex             # baris kosong di sekitar rumus tampilan (eval 14)
```

## Cara memasang

**Claude.ai / aplikasi Claude**
1. Unduh `eyd.skill` dari halaman *Releases* (atau kemas sendiri, lihat bawah).
2. Buka *Settings → Capabilities → Skills*, lalu unggah berkas tersebut.

**Claude Code**
```bash
mkdir -p ~/.claude/skills
git clone https://github.com/madsyair/skill-eyd.git ~/.claude/skills/eyd
```
Untuk satu proyek saja, salin ke `.claude/skills/eyd` di akar proyek.

**Mengemas ulang** setelah mengubah isi (memerlukan [skill-creator](https://github.com/anthropics/skills)):
```bash
python3 -m scripts.package_skill /path/ke/eyd     # dijalankan dari folder skill-creator
```

## Cara memakai

Skill terpicu otomatis setiap kali Claude diminta menulis, menyunting, memeriksa, atau menerjemahkan ke bahasa Indonesia — tidak perlu menyebut "EYD". Contoh permintaan:

- *Perbaiki bahasa abstrak ini dan beri catatan perubahan.*
- *Tulis surat pemberitahuan tracer study, ragam resmi.*
- *Mana yang benar, "di mana" atau "dimana"?*
- *Rapikan paragraf ini supaya lebih padu.*

Dalam mode menyunting, Claude mengembalikan teks hasil suntingan **dan** catatan perubahan berkode kategori. Kodenya: E ejaan, I imbuhan, D kata depan, G gabungan kata, P partikel, H kapital, S angka/singkatan, T tanda baca, K kalimat, M mubazir, L diksi, R ragam, A istilah, dan N pemenggalan kata. Contohnya sebagai berikut.

| Kode | Sebelum → Sesudah | Alasan |
|---|---|---|
| K1 | *Dalam penelitian ini membahas* → *Penelitian ini membahas* | subjek berkata depan |
| E1 | *analisa* → *analisis* | serapan *-is* |
| K3 | *Sehingga* di awal kalimat → digabung | konjungsi intrakalimat |

### Menjalankan pemeriksa sendiri

Skrip ini juga berguna tanpa Claude, misalnya sebagai pemeriksa pra-kirim (*pre-commit*) naskah:

```bash
python3 scripts/periksa.py naskah.md                  # laporan ke layar
python3 scripts/periksa.py naskah.tex                 # LaTeX diratakan: rumus → kata ganti, judul → §
python3 scripts/periksa.py naskah.docx                # lewat pandoc, bila terpasang
python3 scripts/periksa.py naskah.md --ragam populer  # longgarkan aturan ragam cakapan
python3 scripts/periksa.py naskah.md --fix keluar.md  # terapkan perbaikan yang aman, simpan ke berkas baru
python3 scripts/periksa.py naskah.md --json           # keluaran JSON untuk otomasi
```

### Memenggal kata

```bash
python3 scripts/penggal.py ber+jalan makan+an meng+akhir+i intro+speksi menutup BKKBN
python3 scripts/penggal.py --tex makan+an per+tanggung+jawab+kan   # \hyphenation{...} untuk preambel LaTeX
```

Tanda `+` menandai batas morfem (awalan, akhiran, partikel, unsur gabungan) karena skrip tidak mengenali morfem sendiri; jangan beri `+` pada dasar yang luluh (*menutup* → *me-nu-tup*). Tanda `.` memaksa batas suku (*ma.in*) dan `_` melarangnya (*se_udati*). Pasangan *ai, au, ei, oi, eu* ditebak dan diberi catatan `[cek KBBI]`. Pemeriksa `periksa.py` juga menilai penggalan buatan penulis (kategori `N-penggal`): kata terpotong di akhir baris, `\hyphenation{}`, dan `\-` di LaTeX.

Kode keluar `0` berarti tidak ada ERROR; `1` berarti ada. WARNING tidak memengaruhi kode keluar. Kategori `B-gaya` (pembuka klise, kata kabur, penguat kosong, penyangga bertumpuk, verba lemah, kalimat seragam) selalu WARNING karena menyangkut *baik*, bukan *benar*.

Contoh laporan:
```
== periksa.py — naskah.md ==
412 kata, 24 kalimat, rata-rata 17.2 kata/kalimat
ERROR: 3   WARNING: 2
  E-baku         1
  K-awal         1
  L-diksi        1
  T-koma         2

[ERROR  ] baris    5 E-baku       "analisa" → analisis
[ERROR  ] baris    9 K-awal       "Sehingga hasilnya dapat..." → konjungsi intrakalimat tidak mengawali kalimat; ...
[ERROR  ] baris   12 L-diksi      "terdiri dari" → terdiri atas
```

Perlu diingat: pemeriksa bekerja dengan pola, bukan pemahaman. **ERROR hampir selalu benar; WARNING perlu penilaian konteks** (*di mana* dalam kalimat tanya sah, *Ketiga* bisa numeralia, *jika–maka* boleh dalam teks matematis). Temuan pada teks miring diturunkan ke WARNING karena mungkin istilah asing atau judul. Baris yang memuat `→` atau `~~` dianggap catatan penyuntingan dan dilewati, sehingga dokumen yang *membahas* kesalahan tidak ditandai sebagai *melakukan* kesalahan.

## Kebijakan istilah asing dan KBBI

Padanan KBBI **tidak wajib dipakai** bila belum populer bagi pembaca sasaran, tetapi **selalu disertakan sebagai penjelasan** pada penyebutan pertama. Tiga kelas:

| Kelas | Kondisi | Pola | Contoh |
|---|---|---|---|
| A | padanan sudah umum | padanan saja | *unduh, daring, pencilan, pemangku kepentingan* |
| B | padanan dikenal, istilah asing masih lazim | padanan (*asing*) | *pembelajaran mesin (machine learning)* |
| C | padanan belum populer | *asing* (padanan) | **podcast* (siniar)*, **server* (peladen)* |

Padanan dipilih menurut **makna di kalimat**, bukan menurut kata Inggrisnya: satu kata Inggris dapat punya beberapa padanan (*error*: galat, pesan galat, kesalahan tipe I). Setelah penyebutan pertama, satu konsep memakai satu istilah secara konsisten. Glosarium ±100 istilah statistika, sains data, dan komputasi ada di `references/istilah-dan-kbbi.md`.

## Menguji perubahan

Setiap kali mengubah `periksa.py` atau berkas rujukan, jalankan regresi:

```bash
python3 scripts/periksa.py evals/contoh-bersih.md        # harus: ERROR 0; WARNING hanya B-gaya
python3 scripts/periksa.py evals/contoh-gaya.md          # harus: ERROR 0; ≥10 WARNING B-gaya
python3 scripts/periksa.py evals/contoh-bermasalah.md    # harus: puluhan temuan
python3 scripts/periksa.py evals/contoh-latex.tex        # harus: tepat 2 ERROR (Sehingga di awal, terdiri dari)
python3 scripts/periksa.py evals/contoh-singkatan.md     # harus: ≥7 ERROR S-singkatan
python3 scripts/harfiah.py evals/contoh-harfiah.md      # harus: 20 temuan, semuanya di bagian "Harus ditandai" (baris 5–14)
python3 scripts/periksa.py evals/contoh-rumus.tex        # harus: 1 ERROR + 2 WARNING A-rumus
python3 scripts/audit_cakupan.py                         # harus: ERROR 0 (cakupan butir EYD V)
```

`evals/evals.json` memuat enam prompt uji beserta keluaran yang diharapkan untuk menguji perilaku Claude, bukan hanya skripnya. Prinsip yang dipakai selama pengembangan: **menurunkan jumlah temuan tidak ada gunanya bila pemeriksa jadi buta** — setiap perubahan harus tetap menangkap kesalahan pada naskah uji.

## Berkontribusi

Laporan kesalahan yang paling berguna berbentuk satu kalimat contoh + apa yang diharapkan:

- *Temuan palsu*: kalimat yang benar, tetapi ditandai. Sertakan kalimatnya dan kaidah EYD V yang membenarkannya.
- *Kesalahan lolos*: kalimat salah yang tidak tertangkap. Sertakan bentuk benarnya.
- *Kaidah baru*: rujuk bab dan butir EYD V di `references/eyd-v-lengkap.md` atau sumber Badan Bahasa.

Tambahkan kasusnya ke `evals/` bila memungkinkan. Pola yang hanya benar dengan konteks sintaksis (misalnya kata berfungsi ganda) masuk sebagai WARNING, bukan ERROR.

## Riwayat perubahan

### 2026-11-06 — temuan penyuntingan seri buku statistika Bayesian

Pemutakhiran dari penyuntingan tiga naskah buku teknis (±1.000 halaman):

- **Koma sebelum konjungsi subordinatif** (EYD V B.4). `periksa.py` kini memberi ERROR untuk *, sehingga / , agar / , supaya / , karena itu* dan WARNING untuk *, karena / , jika / , meskipun / , ketika / , setelah / …* di tengah kalimat. Sebelumnya hanya koma *sesudah* *sehingga* yang diperiksa, sehingga ±440 kesalahan lolos. Rincian dan pengecualian sah (koma penutup sisipan/aposisi, B.13) di `inventaris-kesalahan.md` T3a–T3b.
- **Subjek sitasi naratif hanya penulis orang**. Manual, panduan, dokumentasi paket, dan lembaga tidak dijadikan subjek kalimat; faktanya ditulis langsung dengan sitasi kurung (`aparat-karya-ilmiah.md` §4d; WARNING di `periksa.py`).
- **Judul tabel dan gambar singkat** (≤ 12 kata, satu frasa) dengan penjelasan sebagai catatan di bawahnya; gambar berpanel memakai (a), (b), (c); subjudul bukan kalimat tanya; tidak ada isi melewati tepi halaman (`aparat-karya-ilmiah.md` §5–6).
- **Nama tidak dipenggal**, termasuk nama asing satu kata; cara mendaftarkannya di LaTeX dengan `\babelhyphenation` (`pemenggalan-kata.md` §4).
- **Istilah**: *random draw* → membangkitkan / nilai bangkitan, bukan "tarikan acak" (`istilah-dan-kbbi.md`).
- Kasus uji baru `evals/contoh-koma-subordinatif.md` (eval 11).

### 2026-11-07 — notasi dan istilah statistika

- *persamaan*, *rumus*, *subbab* huruf kecil di tengah kalimat (ERROR `H-kapital`); cara Quarto (`crossref-eq-prefix: "persamaan"`, `@Eq-` di awal kalimat).
- Pemisah parameter distribusi bila ada koma desimal: *Beta(18,85; 281,15)* (WARNING).
- Istilah: *likelihood* tidak diterjemahkan "kemungkinan" (*maximum likelihood*); *estimate* → estimasi (konsisten); *noise* (bukan "derau"); *sampling*: "penarikan sampel" untuk memilih unit dari populasi vs "membangkitkan"/*sampling* untuk nilai dari distribusi; *draws* dengan jembatan istilah ke "sampel posterior".
- Pemenggalan: tanda hubung tertulis (*Jacobian-nya*) sah sebagai titik pindah baris; nama dikeluarkan dari daftar pemenggalan bahasa.
- Kasus uji baru `evals/contoh-notasi-istilah.md` (eval 12).

### 2026-11-10 — kajian cakupan EYD V, singkatan, dan rumus dalam paragraf

Kajian membandingkan skill dengan situs resmi EYD V butir demi butir (261 butir).
- **Teks resmi dilengkapi**: bab I.A Huruf Abjad, I.C Huruf Konsonan, dan I.E Gabungan Huruf Konsonan sebelumnya tidak ada di `eyd-v-lengkap.md`.
- **Peta cakupan dan audit**: `peta-cakupan-eyd.md` memetakan setiap butir ke ringkasan, rujukan, dan kategori pemeriksa. `audit_cakupan.py` gagal bila ada subbab resmi yang hilang, jumlah butir tidak cocok, atau butir belum dipetakan. Hasil: bab I–III tercakup penuh; bab IV (95 butir serapan umum) diringkas untuk yang tersering.
- **Ringkasan dilengkapi** dengan butir yang belum ada (antara lain I.F.3, I.F.5, I.F.9, II.B.2b, II.G.8, II.G.12, III.A.2, III.A.5–6, III.D.4, III.D.7, III.E.3, III.E.6–9, tanda tanya/seru/elipsis, III.L.3, III.M.2, IV.B). Tiga klaim yang tidak sesuai EYD V dibetulkan: huruf tebal untuk lema kamus, titik pada daftar pustaka, dan koma sebelum *yaitu* sebagai butir tersendiri.
- **Singkatan dan kepanjangannya**: rujukan baru `singkatan-akronim.md`. `periksa.py` (S-singkatan) kini menandai singkatan yang dipakai sebelum atau tanpa diperkenalkan, diperkenalkan berulang, kepanjangan berkapital yang bukan nama diri, imbuhan/klitik tanpa tanda hubung, jamak *-s*, gelar tanpa titik/koma, *dll..*, *Rp.*, *Kg*, *P-3K*, akronim salah bentuk, dan pleonasme (*nomor NIP, data DTSEN*).
- **Rumus tampilan bagian dari paragraf**: teks lanjutan sesudah rumus tidak diindentasi (`aparat-karya-ilmiah.md` §7); `periksa.py` (A-rumus) menandai baris kosong di sekitar rumus di LaTeX/Markdown.
- Kasus uji baru: eval 13–15.

### 2026-12-11 — istilah mengikuti konteks kalimat

- Bagian baru di `istilah-dan-kbbi.md`: empat langkah memilih padanan per kemunculan (makna, bidang, kolokasi, uji ganti), tabel kata bermakna ganda, dan cara mengganti istilah di naskah jadi tanpa cari-ganti global. "Satu konsep, satu istilah" ditegaskan berlaku per makna.
- Pemicu: *recipe* diterjemahkan "resep" di sekitar 80 tempat pada seri buku statistika, padahal maknanya berbeda-beda (mekanisme pembangkit data, prosedur simulasi, aturan *makefile*).
- Kasus uji baru: eval 16.

### 2026-12-11 — pemeriksa terjemahan harfiah

- `scripts/harfiah.py` dan `references/terjemahan-harfiah.json` (38 entri): setiap entri memuat kata, dugaan asal Inggrisnya, pilihan padanan, kata yang harus ada di sekitarnya, dan kata yang menandakan maknanya memang harfiah. Hasilnya muncul di `periksa.py` sebagai A-harfiah, selalu WARNING, tanpa penggantian otomatis.
- `--kosakata` dan `--cari` membantu menemukan kata yang belum terdaftar.
- `periksa.py` kini meratakan `.qmd` dan `.Rmd`, dan nomor baris tetap benar sesudah rumus tampilan bertingkat di Markdown.
- Pengukuran pada seri buku statistika (sepuluh naskah): dari 569 baris prosa yang istilahnya diperbaiki dengan tinjauan manual, 321 (56%) tertandai. Pada naskah sesudah diperbaiki tersisa 8 temuan, semuanya "jalan" yang berarti cara. Sisanya yang luput tidak memuat petunjuk di kalimatnya, jadi tinjauan manual tetap perlu. Daftar disusun dari naskah yang sama, jadi angka itu batas atas untuk naskah lain.
- Kasus uji baru: `contoh-harfiah.md` dan eval 17.

## Sumber

- Badan Pengembangan dan Pembinaan Bahasa. 2022. *Ejaan Bahasa Indonesia yang Disempurnakan Edisi V*. Keputusan Kepala Badan Nomor 0424/I/BS.00.01/2022. https://ejaan.kemendikdasmen.go.id/eyd/
- Kamus Besar Bahasa Indonesia daring. https://kbbi.kemdikbud.go.id/
- Kajian kesalahan berbahasa pada artikel jurnal dan tugas akhir mahasiswa (kesalahan konjungsi, kohesi, dan koherensi), serta rubrik Bahasa Kompas dan Balai Bahasa Provinsi Jawa Barat untuk pasangan konjungsi yang sering tertukar.

## Lisensi

MIT. Teks EYD V adalah dokumen resmi pemerintah yang disalin untuk rujukan; hak atasnya tetap pada Badan Pengembangan dan Pembinaan Bahasa.

## Penulis

Achmad Syahrul Choir — Politeknik Statistika STIS. Dibangun bersama Claude dengan metode *harness engineering* dan *looping engineering*.
