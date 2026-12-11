#!/usr/bin/env python3
"""harfiah.py — menandai kata yang diduga terjemahan harfiah, dinilai dari kalimatnya.

Pemakaian:
  python3 harfiah.py naskah.md [naskah2.qmd ...]      # kata terdaftar + kalimatnya + pilihan padanan
  python3 harfiah.py naskah.md --json
  python3 harfiah.py naskah.md --kosakata [--maks N]  # semua kata (N = paling banyak N kemunculan), untuk menyaring kata yang belum terdaftar
  python3 harfiah.py naskah.md --cari 'pola'          # semua kalimat yang memuat pola (regex)

Daftar kata: references/terjemahan-harfiah.json. Temuan bukan vonis: skrip mengenali kata dan kata di sekitarnya, bukan makna.
Baca kalimatnya, rumuskan maknanya, baru putuskan (istilah-dan-kbbi.md, "Istilah mengikuti konteks kalimat").
Kata di dalam tanda kutip atau huruf miring dilewati karena biasanya kiasan yang disengaja atau istilah asing.
"""
import argparse, json, os, re, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

BERKAS_DAFTAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "references", "terjemahan-harfiah.json")


def baca_daftar(berkas=BERKAS_DAFTAR):
    """Baca dan kompilasi daftar; galat bila ada entri yang tidak lengkap."""
    with open(berkas, encoding="utf8") as f:
        entri = json.load(f)["entri"]
    for e in entri:
        kurang = [k for k in ("kata", "asal", "pola", "padanan") if not e.get(k)]
        if kurang:
            raise ValueError(f"Entri {e.get('kata', '?')} di {berkas} belum memuat: {', '.join(kurang)}")
        for k in ("pola", "wajib", "kecuali"):
            e["_" + k] = re.compile(e[k], re.I) if e.get(k) else None
    return entri


def kalimat_bernomor(teks):
    """Hasilkan (posisi, kalimat, peta posisi ke nomor baris, paragraf). Baris yang dipatahkan di dalam satu paragraf digabung dulu agar konteksnya utuh."""
    from periksa import kalimat_dari, terlindung
    baris, di_kode, paragraf = teks.split("\n"), False, []

    def keluarkan():
        gabung, awal = "", []
        for no, b in paragraf:
            awal.append((len(gabung), no))
            # atribut {#label .kelas} dan rujukan @label bukan prosa
            gabung += re.sub(r"\{[^{}\n]*\}|@[\w-]+", lambda m: " " * len(m.group()), b.strip()) + " "
        posisi = 0
        for k in kalimat_dari(gabung):
            p = gabung.find(k[:40], posisi)
            p = posisi if p < 0 else p
            posisi = p + 1
            yield p, k, awal, gabung
    for i, b in enumerate(baris + [""], 1):
        if b.strip().startswith("```"):
            di_kode = not di_kode
            b = ""
        berhenti = di_kode or not b.strip() or terlindung(b) or re.match(r"\s*([-*+]|\d+[.)]|#|§|\|)\s?", b)
        if berhenti and paragraf:
            yield from keluarkan()
            paragraf = []
        if not di_kode and b.strip() and not terlindung(b):
            paragraf.append((i, b))


def nomor_baris(awal, posisi):
    return [no for p, no in awal if p <= posisi][-1]


def periksa_harfiah(teks, entri=None):
    """Kembalikan temuan A-harfiah (selalu WARNING) beserta kalimatnya."""
    entri = entri if entri is not None else baca_daftar()
    temuan = []
    for p, kal, awal, paragraf in kalimat_bernomor(teks):
        lewati = [m.span() for m in re.finditer(r"\*[^*\n]+\*|(?<!\w)_[^_\n]+_(?!\w)|[\"“][^\"“”]{1,60}[\"”]", kal)]
        for e in entri:
            for m in e["_pola"].finditer(kal):
                if any(a <= m.start() and m.end() <= b for a, b in lewati):
                    continue
                konteks = paragraf if e.get("lingkup") == "paragraf" else kal[:m.start()] + " " + kal[m.end():]
                if e["_wajib"] and not e["_wajib"].search(konteks):
                    continue
                if e["_kecuali"] and e["_kecuali"].search(paragraf[:p + m.start()] + " " + paragraf[p + m.end():]):
                    continue
                temuan.append(dict(baris=nomor_baris(awal, p + m.start()), kategori="A-harfiah", tingkat="WARNING", temuan=m.group(),
                                   saran=f"diduga terjemahan harfiah '{e['asal']}'; menurut konteks: {' / '.join(e['padanan'])} — abaikan bila maknanya memang harfiah",
                                   kalimat=kal.strip()))
    return temuan


def kosakata(teks, maks=None):
    """Kata prosa dan banyaknya; kata miring dilewati karena biasanya istilah asing."""
    c = Counter()
    for _, kal, _, _ in kalimat_bernomor(teks):
        kal = re.sub(r"\*[^*\n]+\*", " ", kal)
        c.update(w.lower() for w in re.findall(r"[^\W\d_]{4,}(?:-[^\W\d_]+)*", kal))
    return {w: n for w, n in sorted(c.items()) if maks is None or n <= maks}


def main():
    from periksa import baca
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("berkas", nargs="+")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--kosakata", action="store_true")
    ap.add_argument("--maks", type=int)
    ap.add_argument("--cari", metavar="POLA")
    a = ap.parse_args()
    teks = {b: baca(b) for b in a.berkas}
    if a.kosakata:
        kata = kosakata("\n\n".join(teks.values()), a.maks)
        print(f"{len(kata)} kata"); print(" ".join(f"{w}({n})" for w, n in kata.items()))
        return
    if a.cari:
        for b, t in teks.items():
            for p, kal, awal, _ in kalimat_bernomor(t):
                for m in re.finditer(a.cari, kal, re.I):
                    print(f"{b}:{nomor_baris(awal, p + m.start())} …{kal[max(0, m.start() - 70):m.end() + 70].strip()}…")
        return
    semua = {b: periksa_harfiah(t) for b, t in teks.items()}
    if a.json:
        print(json.dumps(semua, ensure_ascii=False, indent=1))
        return
    for b, T in semua.items():
        for t in T:
            print(f"{b}:{t['baris']} \"{t['temuan']}\" → {t['saran']}\n    {t['kalimat'][:240]}")
    print(f"{sum(map(len, semua.values()))} temuan di {len(semua)} berkas")


if __name__ == "__main__":
    main()
