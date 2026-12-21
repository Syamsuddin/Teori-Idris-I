#!/usr/bin/env python3
"""
build_index.py — membangkitkan INDEX.md (peta dokumen dan artefak repositori Teori Idris I).

Sumber metadata: TIME_LINE.md (tanggal, label status, ringkasan, dan tautan figur/data/kode per
dokumen). Pengelompokan topik memakai aturan nama berkas di TOPIK di bawah. Tidak ada dependensi
di luar pustaka standar Python.

Jalankan dari root repositori:
    python3 kode/build_index.py
Jalankan ulang setiap kali dokumen, figur, data, kode, atau TIME_LINE.md berubah.
"""
import os
import re
import sys
from collections import defaultdict, OrderedDict
from urllib.parse import unquote, quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TL = os.path.join(ROOT, "TIME_LINE.md")
OUT = os.path.join(ROOT, "INDEX.md")
DIRS = ["docs", "figur", "data", "kode", "makalah"]

BULAN = {"Januari": 1, "Februari": 2, "Maret": 3, "April": 4, "Mei": 5, "Juni": 6, "Juli": 7,
         "Agustus": 8, "September": 9, "Oktober": 10, "November": 11, "Desember": 12}
BULAN_PENDEK = {v: k[:3] for k, v in BULAN.items()}

# ----------------------------------------------------------------------------------------------
# Topik: (kunci, judul, keterangan, [regex atas nama berkas docs/]). Aturan pertama yang cocok menang.
# ----------------------------------------------------------------------------------------------
TOPIK = [
    ("master", "Dokumen-master, neraca, dan protokol",
     "Rujukan status resmi program: makalah-master, neraca falsifikasi, daftar utang, protokol kerja.",
     [r"^Teori_Idris_Makalah\.md$", r"Daftar_(Falsifikasi|Utang_ToE|Tokoh_Teori)", r"Katalog_Temuan",
      r"Ikhtisar_Master", r"Teori_Idris_Status_v1", r"Protokol_Status", r"Program_Analitik",
      r"Utang_Falsifikasi_Terberbobot", r"Neraca_Jembatan", r"Audit_Penjangkaran", r"onboarding-profile"]),
    ("tinjauan", "Tinjauan, sintesis, naskah, dan narasi",
     "Penilaian menyeluruh atas program, naskah siap baca, dan penjelasan populer.",
     [r"Tinjauan_Menyeluruh", r"Rangkuman_Review", r"Narasi_Populer", r"Mengapa_4", r"Sintesis_TekaTeki",
      r"Posisi_Kandidat_ToE", r"Naskah_HasilNegatif", r"Naskah_Fondasi_Gelombang1", r"Penjelasan_Populer",
      r"PSI-SIG_Makalah_", r"Status_Penyatuan", r"Status_Penyeberangan", r"Rxx_BingkaiUtuh"]),
    ("arah", "Arah baru dan penilaian makalah pengguna",
     "Usulan arah setelah stagnasi, makalah PSI v1.0 dan ramalan pelanggaran Lorentz kristal K4-nya (D13), "
     "kajian review pengguna, dan penilaian naskah kiriman.",
     [r"ArahBaru", r"Arah_Baru", r"Dosir_MakalahPSI", r"Dosir_LampiranGrinberg", r"^Lampiran",
      r"Penilaian_Makalah", r"Usulan_Postulat", r"^Kajian_Teori_Idris", r"Tanggapan_KajianReview",
      r"Dosir_TinjauanDimensiSignature", r"Analisis_Naskah", r"Analisis_MakalahImajiner",
      r"Analisis_Kerangka_Lain", r"Analisis_Terobosan_Utang", r"ArsitekturDuaPanah", r"LIV_K4"]),
    ("kristal", "Bibit dan kristal K4, proses D2, dan sektor partikel (Desember 2026)",
     "Jalur PSI III–V: kristal K4, jalan Grover, foton-siklus, proses Hodge–Dirac D2 dan versi waktu diskretnya, "
     "Teorema 3+1, kamus Planck, vakum dan kopling materi–foton, massa, vakum kopling kuat Néel, dinding "
     "domain, foton tautan kuantum, Driston, dan telaah arah yang menyertainya.",
     [r"PSI-0_Kiralitas", r"^PSI_v1\.1_", r"UjiJ1_", r"UjiL1", r"UjiD2_", r"UjiHRW_", r"Teorema_3plus1",
      r"Kamus_Planck", r"UjiEntropiVakum", r"UjiIsiIR", r"UjiKopling", r"UjiBocorKiralitas", r"UjiMassa_",
      r"UjiDindingDomain", r"UjiEtaKoplingKuat", r"UjiSatuDomain", r"UjiFrontLR", r"UjiR1_RhoMax",
      r"UjiFotonTautan", r"UjiCP_D2", r"UjiLatarFoton", r"UjiRelaksasiDriston", r"UjiR3A_", r"Definisi_Driston", r"UjiRV_",
      r"^Rancangan_Uji", r"^Telaah_", r"Analisis_Jalur", r"Rangkuman_Sesi", r"Daftar_Periksa_PraRegistrasi",
      r"Rumusan_Postulat_Kunci", r"^Arsip_Kode_Data"]),
    ("dimensi", "Dimensi emergen, estimator, dan seleksi dimensi",
     "Fondasi PSI/SIG, kalibrasi estimator d_s, aturan tumbuh awal, uji seleksi-4D (statik, variasional, "
     "dinamis), dan finite-size scaling.",
     [r"Fondasi_v0", r"PSI-SIG_T3_temuan", r"PSI-SIG_T3b_", r"T4_4manifold", r"PSI-SIG_T5", r"T6_seleksi",
      r"T6_variasional", r"T6b_", r"T7_", r"T8_generatif", r"T8_catatan", r"T8_seleksi", r"T8b_", r"T8c_",
      r"T8d_", r"MetrikSpektral", r"Level3_", r"Kelahiran4D", r"RuteD_", r"U-Ruang-Emergen", r"EMG1",
      r"U-FSS", r"Guichard"]),
    ("kun", "Teorema keluarga graf kun dan diagnosis fase-blob",
     "Fondasi analitik keluarga graf-tumbuh kun: limit lokal, atom spektral, kovariansi, konsentrasi d_s, "
     "parameter orde, serangan lokalisasi, empat syarat aturan-tumbuh, dan bukti manual.",
     [r"_bukti\.md$", r"B1_draf", r"anisotropi_revisi", r"PSI-SIG_T1_", r"PSI-SIG_T2_", r"PSI-SIG_T2c_",
      r"PSI-SIG_T3_Lema", r"PSI-SIG_T4_Konsentrasi", r"PSI-SIG_T6_ParameterOrde", r"PSI-SIG_T8_TeoremaA",
      r"Serangan[123]_", r"RE1_", r"KOV_", r"DEG1_", r"HUB1_", r"DK1_", r"AK4_", r"B1prime_", r"B2_Heis",
      r"CLIF_", r"KP1_", r"Uji1_", r"UjiAnisotropi", r"CelahKappa4", r"DerivasiMesoskala", r"Serangan_Bobot",
      r"PemilihanJalur"]),
    ("aksi", "Serangan aksi atas seleksi-4D",
     "Aksi Benincasa–Dowker, aksi lokal dan non-lokal, lever-arm N besar, hub dan Pachner-4D.",
     [r"SeranganAksi", r"SeranganBenincasa", r"UjiAksiNonLinier", r"UjiAlphaNbesar", r"UjiRabJenuh",
      r"UjiStoneUniteritas", r"UjiPenggarisIntensif", r"KonfirmasiLever", r"VonisPlateau", r"Analisis_Alpha",
      r"SeranganParentGeometris", r"U2-R3kb", r"R3k_"]),
    ("lorentz", "Lorentzian, kausalitas, CDT, dan uji L = 20",
     "Jembatan Lorentzian R3, foliasi kausal, ensembel CDT, uji penentu L = 20, dan infrastruktur komputasi.",
     [r"PSI-SIG_R3", r"U-CDT", r"U-Foliasi", r"U-Extended", r"UjiTumpukan", r"U-FlipTanda",
      r"Pemetaan_D_", r"Histeresis", r"Algoritma_Uji_L20", r"Spek_VPS", r"Setup_VPS", r"Numba_Profiling",
      r"UjiDiferensial", r"UjiUlangPlateau", r"CATATAN_README_lama"]),
    ("gravitasi", "Gravitasi",
     "Persamaan Einstein dari informasi, gravitasi kuantum, graviton, gravitasi entropik, nilai G.",
     [r"Formalisme_Gravitasi", r"R5_", r"U-R5", r"U6_", r"U7_", r"U-K1_", r"U-Jacobson", r"U-WaktuLokal",
      r"U-Friedmann"]),
    ("kuantum", "Ranah kuantum",
     "Evolusi uniter, kaidah Born, statistik spektral, Bell/CHSH, keterjeratan multipartit, Heisenberg.",
     [r"R4", r"Ranah_Kuantum", r"U-Bell", r"U-Multipartite", r"U-Dualisme", r"Heisenberg",
      r"Pemetaan_[ABCE]_"]),
    ("materi", "Materi, gauge, generasi, dan Model Standar",
     "Cacat topologis sebagai materi, grup gauge, fermion dan tiga generasi, Jarlskog/CP, khiralitas, "
     "Koide, massa, dan memori kemiringan (KMR1).",
     [r"Materi_", r"U-Gauge", r"Konsolidasi_Gauge", r"Fermion", r"U-Generasi", r"Jarlskog", r"KunciMuKappa",
      r"DistribusiLubang", r"UKhiral", r"UKuatCP", r"UMagnitudo", r"USM", r"UTaksonomi", r"UFaseKoide",
      r"UFraksiCacat", r"UInterceptKun", r"Lepton_Koide", r"PetaSerangan_SM", r"SeranganUtangAkar",
      r"GarisTunneling", r"Faktor217", r"KuantisasiMassa", r"JangkarD", r"KMR1"]),
    ("kosmo", "Waktu, Driston, kosmologi, dan skala Planck",
     "Hipotesis Driston dan panah waktu, CMB, horizon, rasio tensor, bariogenesis, energi gelap, rezim "
     "Planck, kesetaraan informasi–energi, jangkar numerik.",
     [r"Driston", r"U-CMB", r"U-K2", r"ProblemHorizon", r"RasioTensor", r"Bariogenesis", r"Materi-gelap",
      r"Planck", r"Info_Energi", r"Sintesis_benih", r"Konstanta_Roadmap", r"RantaiEta", r"Tiga_Jangkar",
      r"JangkarLanjut"]),
    ("pustaka", "Kajian pustaka dan dosir bidang",
     "Penilaian buku dan makalah luar (vonis membantu/tidak), dan dosir fondasi per bidang.",
     [r"PSI-SIG_Analisis_", r"PSI-SIG_Temuan_", r"Herstein", r"Hitchman", r"Macaulay2", r"Watrous",
      r"Zhao_", r"Triase_", r"^dosir-"]),
    ("terapan", "Proyek sampingan dan terapan",
     "X-Propulsion, insight teknologi, dan masalah ML. Di luar inti uji PSI/SIG.",
     [r"x_propulsion", r"X-Propulsion", r"Insight_Teknologi", r"MasalahML"]),
]

# Kode uji yang punya prereg: kode -> pola nama dokumen hasil tambahan (selain rujukan TIME_LINE)
LABEL_URUT = ["GUGUR", "LOLOS", "SEBAGIAN", "CAMPURAN", "TAK-TERPUTUSKAN", "TERKONFIRMASI", "KOREKSI",
              "RANCANGAN", "KAJIAN", "NASKAH", "DOKUMEN-MASTER", "CATATAN"]

LINK_RE = re.compile(r"\[([^\]]+)\]\(((?:docs|figur|data|kode|makalah)/[^)]+)\)")
ENTRY_RE = re.compile(r"^- \*\*\[([A-Z-]+)\] (.*?)\*\*(.*?)— \[dokumen\]\((docs/[^)]+)\)")
DATE_RE = re.compile(r"^### (\d{1,2}) (\w+) (\d{4})")
FASE_RE = re.compile(r"^## Fase (\d+) — (.*)")


def link(path, text=None):
    """Tautan Markdown relatif; path di-encode agar spasi/karakter khusus aman."""
    return f"[{text or os.path.basename(path)}]({quote(path)})"


def cell(s):
    return s.replace("|", "\\|").replace("\n", " ").strip()


def potong(s, n):
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) <= n:
        return s
    cut = s[:n].rsplit(" ", 1)[0]
    # jangan memotong di tengah ekspresi $...$
    if cut.count("$") % 2:
        cut = cut[:cut.rfind("$")].rstrip()
    return cut.rstrip(",;:") + " …"


def tgl_pendek(t):
    d, m, y = t
    return f"{d} {BULAN_PENDEK[m]}"


def parse_timeline():
    entries = OrderedDict()   # docs/x.md -> dict
    loose = []                # (tanggal, path) berkas yang tak dirujuk dokumen
    fase = None
    tanggal = None
    cur = None
    with open(TL, encoding="utf-8") as f:
        lines = f.read().splitlines()
    for ln in lines:
        if ln.startswith("## ") and not ln.startswith("## Fase"):
            if ln.startswith("## Neraca") or ln.startswith("## Koreksi") or ln.startswith("## Cara"):
                cur = None
                tanggal = None
            m = None
        m = FASE_RE.match(ln)
        if m:
            fase = int(m.group(1))
            continue
        m = DATE_RE.match(ln)
        if m:
            tanggal = (int(m.group(1)), BULAN[m.group(2)], int(m.group(3)))
            cur = None
            continue
        if tanggal is None:
            continue
        m = ENTRY_RE.match(ln)
        if m:
            label, judul, ekor, path = m.groups()
            path = unquote(path)
            cur = entries.setdefault(path, {
                "path": path, "label": label, "judul": judul.strip(), "tanggal": tanggal, "fase": fase,
                "pengguna": "tulisan pengguna" in ekor, "hasil": "", "diuji": "", "langkah": "",
                "refs": [], "revisi": ""})
            continue
        if ln.startswith("- *Berkas lain"):
            for _, p in LINK_RE.findall(ln):
                loose.append((tanggal, fase, unquote(p)))
            cur = None
            continue
        if ln.startswith("- ") and not ln.startswith("- **["):
            # butir peristiwa (unggahan makalah, pra-registrasi pertama, publikasi)
            for _, p in LINK_RE.findall(ln):
                loose.append((tanggal, fase, unquote(p)))
            cur = None
            continue
        if cur is not None:
            s = ln.strip()
            for key, tag in (("hasil", "*Hasil:*"), ("diuji", "*Diuji:*"), ("langkah", "*Langkah:*")):
                if s.startswith(tag):
                    cur[key] = s[len(tag):].strip()
            if s.startswith("*Rujukan:*"):
                for _, p in LINK_RE.findall(s):
                    p = unquote(p)
                    if p not in cur["refs"]:
                        cur["refs"].append(p)
            if s.startswith("*Direvisi sampai"):
                cur["revisi"] = s.strip("* ")
    return entries, loose


def topik_dari(nama):
    for key, _, _, pats in TOPIK:
        for p in pats:
            if re.search(p, nama):
                return key
    return "lain"


def kode_uji(nama):
    """Kode uji pendek dari nama berkas, mis. PSI-SIG_KMR1_MemoriKemiringan.md -> KMR1."""
    b = os.path.splitext(os.path.basename(nama))[0]
    b = re.sub(r"^PSI-SIG_", "", b)
    m = re.match(r"^(T\d+[a-d]?|R\d[a-k]?|R3WHI|U\d+|U2-R3kb|KMR1|KOV|KP1|DEG1|DK1|EMG1|HUB1|AK4|RE1|CLIF|"
                 r"KJ1|B1prime|B1|B2|T2c|Serangan\d|Uji\d)(?=_|$)", b)
    if m:
        return m.group(1)
    m = re.search(r"_(KJ1|KMR1|T8d|R3k)(?:_|$)", b)
    return m.group(1) if m else ""


def main():
    entries, loose = parse_timeline()
    repo = {d: sorted(os.listdir(os.path.join(ROOT, d))) for d in DIRS}
    semua = {f"{d}/{f}" for d in DIRS for f in repo[d] if not f.startswith(".")}

    # indeks terbalik: berkas -> dokumen yang merujuknya
    rujuk = defaultdict(list)
    for e in entries.values():
        for p in e["refs"]:
            rujuk[p].append(e["path"])
    tanggal_berkas = {}
    for t, fz, p in loose:
        tanggal_berkas.setdefault(p, t)
    for e in entries.values():
        for p in e["refs"]:
            tanggal_berkas.setdefault(p, e["tanggal"])

    docs_tanpa_entri = sorted(p for p in semua if p.startswith("docs/") and p not in entries)
    tertaut = set(entries) | set(rujuk) | {p for _, _, p in loose}
    tak_tertaut = sorted(p for p in semua if p not in tertaut and not p.startswith("docs/")
                         and p not in ("kode/build_index.py", "kode/build_graph3d.py",
                                       "kode/build_readme_assets.py"))

    per_topik = defaultdict(list)
    for e in entries.values():
        e["topik"] = topik_dari(os.path.basename(e["path"]))
        e["kode"] = kode_uji(e["path"])
        per_topik[e["topik"]].append(e)
    for v in per_topik.values():
        v.sort(key=lambda e: (e["tanggal"][2], e["tanggal"][1], e["tanggal"][0]))

    cacah_label = defaultdict(int)
    for e in entries.values():
        cacah_label[e["label"]] += 1

    o = []
    w = o.append
    w("# INDEX — Peta dokumen dan artefak Teori Idris I")
    w("")
    w("<!-- Dibangkitkan oleh kode/build_index.py dari TIME_LINE.md. Jangan disunting manual; "
      "ubah skripnya lalu jalankan ulang: python3 kode/build_index.py -->")
    w("")
    w(f"Peta seluruh isi repositori: {len(repo['docs'])} dokumen, {len(repo['makalah'])} PDF, "
      f"{len(repo['figur'])} figur, {len(repo['data'])} berkas data "
      f"({sum(1 for f in repo['data'] if f.startswith('prereg_'))} pra-registrasi), dan "
      f"{len(repo['kode'])} berkas kode. Status dan ringkasan tiap dokumen diambil dari "
      f"[TIME_LINE.md](TIME_LINE.md), yang tetap menjadi rujukan lengkap per tanggal. Status adalah status "
      f"**pada tanggal dokumen itu**; beberapa klaim kemudian dikoreksi (lihat "
      f"[Koreksi dan pembalikan](TIME_LINE.md#koreksi)).")
    w("")
    w("## Cara memakai indeks ini")
    w("")
    w("| ingin mencari | buka bagian | atau grep |")
    w("|---|---|---|")
    w("| status terkini sebuah klaim | [§1 Titik masuk](#1-titik-masuk) → neraca | `grep -n 'A8\\|C1' docs/PSI-SIG_Daftar_Falsifikasi.md` |")
    w("| semua dokumen tentang satu tema | [§2 Peta topik](#2-peta-topik) | `grep -n '^### ' INDEX.md` |")
    w("| berkas pra-registrasi, bukti, hasil, figur satu uji | [§3 Daftar uji ber-pra-registrasi](#3-daftar-uji-ber-pra-registrasi) | `grep -n 'KMR1' INDEX.md` |")
    w("| dokumen yang memakai figur/data/kode tertentu | [§4 Indeks terbalik](#4-indeks-terbalik-berkas--dokumen) | `grep -n 'fss_trap.png' INDEX.md` |")
    w("| arti awalan nama berkas (T3, R3g, U-…, B1′) | [§5 Konvensi nama](#5-konvensi-nama-berkas-dan-kode-uji) | — |")
    w("| apa yang terjadi pada tanggal tertentu | [TIME_LINE.md](TIME_LINE.md) | `grep -n '### 19 November' TIME_LINE.md` |")
    w("")
    w("Label status: " + ", ".join(f"**{l}** {cacah_label[l]}" for l in LABEL_URUT if cacah_label[l]) +
      ". Definisinya ada di kepala [TIME_LINE.md](TIME_LINE.md). Penanda ✍ berarti dokumen ditulis "
      "pengguna, bukan keluaran sesi kerja.")
    w("")

    # ---------------- §1 titik masuk ----------------
    w("## 1. Titik masuk")
    w("")
    w("| pertanyaan | berkas |")
    w("|---|---|")
    titik = [
        ("Gambaran program, konvensi, cara reproduksi", "README.md"),
        ("Arah dan peta akses untuk agen AI (semua agen)", "AGENTS.md"),
        ("Instruksi kerja lengkap untuk agen AI", "CLAUDE.md"),
        ("Klaim mana yang lolos, gugur, masih berisiko (neraca)", "docs/PSI-SIG_Daftar_Falsifikasi.md"),
        ("Apa yang belum diturunkan dan penghalangnya", "docs/PSI-SIG_Daftar_Utang_ToE.md"),
        ("Vonis menyeluruh per 27 Oktober 2026; mengapa 𝔻 = 0,035 gugur", "docs/Teori_Idris_Tinjauan_Menyeluruh.md"),
        ("Jebakan klaim dimensi emergen; hukum (d_s − 4)L² → 2π²⟨1/c⟩", "docs/Naskah_HasilNegatif_DimensiEmergen.md"),
        ("Arah aktif: PSI v1.0, tiga dimensi ruang tanpa dipasang", "makalah/Teori_Idris_Postulat_Supremasi_Informasi.pdf"),
        ("Penilaian dan verifikasi PSI v1.0", "docs/PSI-SIG_Dosir_MakalahPSI_v1.md"),
        ("Panah waktu dan vonis KJ1", "docs/PSI-SIG_ArsitekturDuaPanah_KJ1.md"),
        ("Tiga rute pasca-stagnasi yang tidak memasang jawabannya", "docs/PSI-SIG_ArahBaru_PascaStagnasi.md"),
        ("Tag status derivasi T1–T4 dan uji sirkularitas", "docs/PSI-SIG_Protokol_Status-Derivasi.md"),
        ("Daftar tugas teorema (limit, ensembel, estimator)", "docs/PSI-SIG_Program_Analitik_Matematika.md"),
        ("Makalah-master (dokumen teknis terpanjang)", "docs/Teori_Idris_Makalah.md"),
        ("Pengantar untuk pembaca umum", "docs/Teori_Idris_Narasi_Populer.md"),
        ("Buku: Supremasi Informasi dan Asal-Usul Realitas", "makalah/Teori-Idris.pdf"),
        ("Contoh pra-registrasi lengkap", "data/prereg_KMR1.json"),
        ("Contoh bukti manual sebelum komputasi", "docs/KMR1_bukti.md"),
        ("Estimator dimensi spektral (d_heat, d_weyl, d_haus)", "kode/tifpy_spectral.py"),
        ("Papan skor (tidak diturunkan dari neraca, jangan dikutip sebagai bukti)", "figur/toe_scorecard.png"),
        ("Neraca per entri dan riwayat perubahan statusnya", "TIME_LINE.md"),
    ]
    for q, p in titik:
        w(f"| {q} | {link(p, p)} |")
    w("")
    w("**Makalah terbit (`makalah/`):**")
    w("")
    for f in repo["makalah"]:
        p = f"makalah/{f}"
        t = tanggal_berkas.get(p)
        w(f"- {link(p, f)}" + (f" — masuk arsip {t[0]} {[k for k, v in BULAN.items() if v == t[1]][0]} {t[2]}" if t else ""))
    w("")

    # ---------------- §2 peta topik ----------------
    w("## 2. Peta topik")
    w("")
    w("Setiap dokumen muncul tepat di satu topik, berurutan menurut tanggal. Baris kedua tiap butir memuat "
      "ringkasan hasil (dipotong), baris ketiga artefak yang dirujuk dokumen itu (figur, data, kode). "
      "Ringkasan lengkap ada di entri TIME_LINE.md bertanggal sama.")
    w("")
    judul_topik = [(k, j, d) for k, j, d, _ in TOPIK] + [("lain", "Lain-lain", "Dokumen yang tidak cocok aturan topik mana pun.")]
    w("| # | topik | dokumen |")
    w("|---|---|---|")
    for i, (k, j, _) in enumerate(judul_topik, 1):
        if per_topik.get(k):
            anchor = re.sub(r"[^a-z0-9 -]", "", f"2{i} {j}".lower()).replace(" ", "-")
            w(f"| 2.{i} | [{j}](#{anchor}) | {len(per_topik[k])} |")
    w("")
    for i, (k, j, d) in enumerate(judul_topik, 1):
        es = per_topik.get(k)
        if not es:
            continue
        w(f"### 2.{i} {j}")
        w("")
        w(f"*{d}*")
        w("")
        for e in es:
            kode = f" `{e['kode']}`" if e["kode"] else ""
            pg = " ✍" if e["pengguna"] else ""
            w(f"- **[{e['label']}]**{kode} {link(e['path'], os.path.basename(e['path']))} · "
              f"{tgl_pendek(e['tanggal'])}{pg} — {potong(e['judul'], 140)}")
            ring = e["hasil"] or e["diuji"] or e["langkah"]
            if ring:
                w(f"  <br>↳ {potong(ring, 180)}")
            if e["refs"]:
                grup = defaultdict(list)
                for p in e["refs"]:
                    grup[p.split("/")[0]].append(p)
                bag = []
                for dname in ("figur", "data", "kode", "docs", "makalah"):
                    if grup[dname]:
                        bag.append(", ".join(f"`{p}`" for p in grup[dname]))
                w("  <br>⤷ " + " · ".join(bag))
        w("")

    # ---------------- §3 uji ber-prereg ----------------
    w("## 3. Daftar uji ber-pra-registrasi")
    w("")
    w("Pra-registrasi dibekukan sebelum data pertama dihitung (yang pertama 30 Juli 2026). Kolom *dokumen* "
      "adalah dokumen yang merujuk berkas prereg itu; statusnya adalah label dokumen tersebut. Bukti manual "
      "dicocokkan lewat kode uji.")
    w("")
    w("| kode | pra-registrasi | dibekukan | bukti manual | dokumen hasil (status) | data dan figur hasil |")
    w("|---|---|---|---|---|---|")
    bukti = {re.sub(r"_bukti\.md$|_draf_pernyataan\.md$", "", f): f"docs/{f}" for f in repo["docs"]
             if f.endswith("_bukti.md") or f.endswith("_draf_pernyataan.md")}
    for f in repo["data"]:
        if not f.startswith("prereg_"):
            continue
        p = f"data/{f}"
        kode = f[len("prereg_"):-len(".json")]
        try:
            import json
            with open(os.path.join(ROOT, p), encoding="utf-8") as fh:
                beku = json.load(fh).get("dibekukan_utc", "")
        except Exception:
            beku = ""
        beku = beku[:10] if beku else "—"
        dok = rujuk.get(p, [])
        kode_dasar = kode.split("_")[0]
        b = bukti.get(kode_dasar) or bukti.get(kode)
        hasil_art = []
        for dpath in dok:
            for r in entries[dpath]["refs"]:
                if r == p or r.startswith("data/prereg_"):
                    continue
                if (r.startswith("data/") or r.startswith("figur/")) and kode_dasar.lower() in r.lower():
                    if r not in hasil_art:
                        hasil_art.append(r)
        dok_s = "<br>".join(f"{link(d)} ({entries[d]['label']})" for d in dok) or "*(tak dirujuk dokumen mana pun)*"
        art_s = ", ".join(link(r) for r in hasil_art) or "—"
        w(f"| `{kode}` | {link(p)} | {beku} | {link(b) if b else '—'} | {dok_s} | {art_s} |")
    w("")

    # ---------------- §4 indeks terbalik ----------------
    w("## 4. Indeks terbalik: berkas → dokumen")
    w("")
    w("Setiap figur, data, dan kode beserta dokumen yang merujuknya. Berkas yang tidak dirujuk dokumen mana "
      "pun ditandai *(tanpa dokumen)* dengan tanggal simpannya. Satu baris per berkas, jadi `grep` nama berkas "
      "langsung memberi dokumennya.")
    w("")
    for dname, judul in (("figur", "4.1 Figur (`figur/`)"), ("data", "4.2 Data (`data/`)"),
                         ("kode", "4.3 Kode (`kode/`)")):
        w(f"### {judul}")
        w("")
        w("| berkas | dirujuk oleh |")
        w("|---|---|")
        for f in repo[dname]:
            if f.startswith("."):
                continue
            p = f"{dname}/{f}"
            dok = rujuk.get(p, [])
            if dok:
                s = ", ".join(link(d, os.path.splitext(os.path.basename(d))[0]) for d in dok)
            else:
                t = tanggal_berkas.get(p)
                s = f"*(tanpa dokumen{', ' + tgl_pendek(t) + ' ' + str(t[2]) if t else ''})*"
            w(f"| {link(p, f)} | {s} |")
        w("")

    # ---------------- §5 konvensi nama ----------------
    w("## 5. Konvensi nama berkas dan kode uji")
    w("")
    w("| awalan atau pola | arti | contoh |")
    w("|---|---|---|")
    konv = [
        ("`PSI-SIG_T1`–`T8` (Juli awal)", "seri uji fondasi: aturan tumbuh (T3), uji 4-manifold (T4), seleksi dimensi statik/variasional/entropik/dinamis (T5–T8)", "`PSI-SIG_T5_seleksi_dimensi.md`"),
        ("`PSI-SIG_T1_`…`T8_TeoremaA` (akhir Juli)", "seri teorema keluarga kun (Program Analitik): limit lokal, atom, kovariansi, konsentrasi, parameter orde, Teorema A — kode sama, seri berbeda", "`PSI-SIG_T2_KetiadaanAtom.md`"),
        ("`R3a`–`R3k`, `R3WHI`", "jembatan Lorentzian: kerucut cahaya, foliasi, flip Delaunay/Pachner, persamaan Einstein", "`PSI-SIG_R3g_3plus1.md`"),
        ("`R4`, `R4a`–`R4c`", "program ranah kuantum: uniter, Born, statistik spektral", "`PSI-SIG_R4b_born.md`"),
        ("`R5`, `U-R5+`, `U-R5++`", "gravitasi kuantum dan graviton", "`PSI-SIG_U-R5++c_PropagatorSpin2.md`"),
        ("`U-<Nama>`, `U<n>`", "pelunasan butir Daftar Utang ToE dengan nama yang sama", "`PSI-SIG_U-Gauge-SU3_Warna.md`"),
        ("`Serangan…`, `Uji…`", "serangan terarah pada satu utang atau uji vonis", "`PSI-SIG_Serangan3_H1.md`"),
        ("`KMR1`, `KOV`, `KP1`, `DEG1`, `DK1`, `EMG1`, `HUB1`, `AK4`, `RE1`, `CLIF`, `KJ1`, `B1′`, `B2`", "uji ber-pra-registrasi pasca 30 Juli (lihat §3)", "`PSI-SIG_DK1_DimensiKausal.md`"),
        ("`<KODE>_bukti.md`", "bukti manual yang ditulis sebelum komputasi", "`docs/CLIF_bukti.md`"),
        ("`Dosir_…`", "dosir penilaian atau dosir arah (bukan hasil uji)", "`PSI-SIG_Dosir_MakalahPSI_v1.md`"),
        ("`Analisis_…`, `Temuan_…`, `dosir-…`", "kajian pustaka; akhiran `_TIDAK` = vonis tidak membantu", "`PSI-SIG_Analisis_Khumalo_TIDAK.md`"),
        ("`Pemetaan_A`–`E`", "pemetaan teorema baku ke klaim SIG (Chung, Stone, Tsirelson, Sylvester, Fadell–Neuwirth)", "`PSI-SIG_Pemetaan_C_Tsirelson.md`"),
        ("`Driston_…`", "hipotesis Driston: wadah I+E, panah waktu, kosmologi", "`PSI-SIG_Driston_PanahWaktu.md`"),
        ("`Teori_Idris_…`", "naskah tingkat program (makalah-master, tinjauan, narasi)", "`Teori_Idris_Tinjauan_Menyeluruh.md`"),
        ("`data/prereg_<KODE>.json`", "pra-registrasi beku; `data/<KODE>_*.json` hasilnya", "`data/prereg_KJ1.json`"),
        ("`figur/<KODE>_vonis.png`", "figur vonis uji, keterangan metode di dalam gambar", "`figur/KJ1_vonis.png`"),
        ("`kode/tifpy_*.py`", "modul inti prototipe tifpy", "`kode/tifpy_generative.py`"),
    ]
    for a, b_, c in konv:
        w(f"| {a} | {b_} | {c} |")
    w("")
    w("Catatan: `PSI-SIG_Analisis_Terobosan_Utang.md`, `…(1).md`, dan `…(2).md` adalah versi berbeda dari "
      "dokumen yang sama. Sekitar 94 dokumen lama memuat penanda gambar lingkungan kerja lama "
      "(`{{artifact:…}}`, path `/Users/syams/.claude-science/…`); figurnya tersedia di `figur/` dan tertaut "
      "dari indeks ini.")
    w("")

    # ---------------- §6 pemeriksaan kelengkapan ----------------
    w("## 6. Pemeriksaan kelengkapan")
    w("")
    w(f"- Dokumen di `docs/` tanpa entri TIME_LINE: {len(docs_tanpa_entri)}" +
      ("" if not docs_tanpa_entri else " — " + ", ".join(link(p) for p in docs_tanpa_entri)))
    w(f"- Berkas figur/data/kode/makalah yang tidak tertaut sama sekali: {len(tak_tertaut)}" +
      ("" if not tak_tertaut else " — " + ", ".join(link(p) for p in tak_tertaut)))
    lain = per_topik.get("lain", [])
    w(f"- Dokumen tanpa topik (masuk Lain-lain): {len(lain)}")
    w("")
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(o) + "\n")
    print(f"INDEX.md ditulis: {len(entries)} dokumen, {len(rujuk)} berkas dirujuk, "
          f"tanpa-entri={len(docs_tanpa_entri)}, tak-tertaut={len(tak_tertaut)}, lain-lain={len(lain)}",
          file=sys.stderr)
    for e in lain:
        print("  lain:", e["path"], file=sys.stderr)


if __name__ == "__main__":
    main()
