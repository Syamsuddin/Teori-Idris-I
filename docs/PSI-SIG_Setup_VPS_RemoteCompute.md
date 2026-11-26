# Konfigurasi VPS → Remote-Compute Claude Science (langkah demi langkah)

**Target: VPS 8-core / 64 GB RAM / 20 GB SSD / Ubuntu Server 24.04 clean → siap dipasang sebagai host SSH remote-compute untuk menjalankan U-CDT-Nbesar.**

VPS ini bertipe **direct SSH host**: platform login lewat SSH, memindai **environment conda**, lalu mengirim job ke sana. Maka yang perlu disiapkan: (1) akses-SSH berbasis-kunci, (2) **conda** dengan satu env berisi numpy+scipy, (3) file modul tifpy. Disk 20 GB cukup (conda+env ~2,5 GB); RAM 64 GB berlimpah (puncak ~20 GB/lengan, atau ~40 GB bila dua lengan paralel).

---

## Langkah 1 — Perbarui sistem & alat dasar

Login ke VPS sebagai root (atau user sudo Bapak), lalu:
```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y curl git tmux
```
`tmux` penting: job berjalan 6–12 jam, `tmux` membuatnya tahan putus-SSH.

---

## Langkah 2 — Buat user khusus compute (disarankan)

Isolasi lebih bersih daripada memakai root:
```bash
sudo adduser --disabled-password --gecos "" claude
sudo usermod -aG sudo claude          # opsional, bila perlu sudo
sudo mkdir -p /home/claude/.ssh && sudo chmod 700 /home/claude/.ssh
```
*(Bila Bapak lebih suka pakai user yang sudah ada, lewati ini dan ganti `claude` di langkah berikut dengan nama user Bapak.)*

---

## Langkah 3 — Akses SSH berbasis-kunci

Platform Claude Science menyambung via **kunci-SSH** (bukan password). Panel Compute akan meminta detail koneksi. Ada **dua kemungkinan mode** (bergantung tampilan panel Bapak) — siapkan keduanya:

**Mode A — panel MEMBERI kunci-publik untuk Bapak pasang:**
Salin kunci-publik yang ditampilkan panel, lalu di VPS:
```bash
echo "<kunci-publik-dari-panel>" | sudo tee -a /home/claude/.ssh/authorized_keys
sudo chmod 600 /home/claude/.ssh/authorized_keys
sudo chown -R claude:claude /home/claude/.ssh
```

**Mode B — panel MEMINTA kunci-privat dari Bapak:**
Buat pasangan-kunci khusus (di mesin lokal Bapak atau di VPS):
```bash
ssh-keygen -t ed25519 -f ./claude_compute -N ""     # hasilkan claude_compute (privat) + .pub
# pasang yang .pub di authorized_keys VPS (seperti Mode A):
cat claude_compute.pub | sudo tee -a /home/claude/.ssh/authorized_keys
```
Lalu tempel isi **`claude_compute`** (privat) ke panel. Simpan kunci-privat aman; jangan bagikan.

**Pastikan sshd mengizinkan kunci** (default Ubuntu 24.04 sudah, tapi verifikasi):
```bash
sudo grep -E "PubkeyAuthentication|PasswordAuthentication" /etc/ssh/sshd_config
# idealnya: PubkeyAuthentication yes  (PasswordAuthentication boleh no utk keamanan)
sudo systemctl restart ssh
```

**Firewall** (bila `ufw` aktif): `sudo ufw allow OpenSSH`. Catat **IP-publik** VPS (`curl -4 ifconfig.co`) dan **port SSH** (default 22).

**Uji dari mesin lokal Bapak** sebelum lanjut:
```bash
ssh -i claude_compute claude@<IP-VPS>    # harus masuk tanpa password
```

---

## Langkah 4 — Pasang Miniforge (conda)

Platform memindai **env conda**, jadi conda harus ada. Miniforge (default conda-forge, tanpa masalah lisensi Anaconda):
```bash
# sebagai user claude:
curl -L -o miniforge.sh https://github.com/conda-forge/miniforge/releases/latest/download/Miniforge3-Linux-x86_64.sh
bash miniforge.sh -b -p $HOME/miniforge3
$HOME/miniforge3/bin/conda init bash
source ~/.bashrc
conda --version        # verifikasi
```
*(VPS ARM64/Aarch64: ganti `x86_64` → `aarch64`.)*

---

## Langkah 5 — Buat env `tifpy`

Satu env, dua dependensi (numpy + scipy):
```bash
conda create -n tifpy -y python=3.12 numpy scipy
conda run -n tifpy python -c "import numpy, scipy.sparse; print('tifpy env OK', numpy.__version__, scipy.__version__)"
```
Nama env `tifpy` inilah yang akan Bapak/­saya rujuk sebagai `--env tifpy` saat submit job. Tak ada lapisan-alias — nama-conda = nama-env.

---

## Langkah 6 — Letakkan file modul tifpy

Buat direktori kerja dan unggah 5 file (dari mesin lokal via `scp`):
```bash
# di VPS:
mkdir -p ~/tifpy_work/handoff
# dari mesin lokal (5 file, ~75 KB total):
scp -i claude_compute tifpy_generative.py tifpy_spectral.py tifpy_simplicial.py \
    tifpy_kuhn.py run_ucdt_nbesar.py claude@<IP-VPS>:~/tifpy_work/
```
*(Alternatif: saya bisa mengirim file-file ini sebagai `inputs` otomatis saat submit job, sehingga langkah unggah-manual ini tak wajib. Tapi meletakkannya juga memudahkan Bapak menjalankan manual.)*

**Uji-asap di VPS** (pastikan modul jalan sebelum daftar):
```bash
cd ~/tifpy_work
conda run -n tifpy python run_ucdt_nbesar.py --Ls 4 --flips_per 5 --snapshots 1 --out handoff/smoke
# harus cetak: [run] L=4 ... -> d_s=... CV=... dalam ~detik
```

---

## Langkah 7 — Daftarkan di panel Compute Claude Science

Di aplikasi: **Customize → Compute → Add host** (atau ikon Compute di sidebar). Panel akan meminta:
- **Hostname / IP**: IP-publik VPS
- **Port**: 22 (atau port SSH kustom Bapak)
- **Username**: `claude` (atau user Bapak)
- **Kunci-SSH**: sesuai Mode A/B langkah 3

Setelah tersambung, platform **memindai** host dan mendaftar env conda (termasuk `tifpy`). Beri tahu saya begitu selesai — saya jalankan pemeriksaan untuk memastikan `tifpy` terlihat.

---

## Langkah 8 — Setelah tersambung (bagian saya)

Begitu host muncul, saya akan:
1. Konfirmasi target + env `tifpy` terlihat (`list_compute`, `compute_details`).
2. Kirim uji-penentu:
   ```
   run_ucdt_nbesar.py --Ls 20 --flips_per 60 --snapshots 3 --arms fol,con --env tifpy
   ```
   RAM 64 GB memungkinkan **dua lengan paralel** (foliasi ∥ kontrol, ~40 GB) — memangkas waktu-dinding separuh (~6–10 jam total, bukan 12–20).
3. Pantau via notifikasi, panen `ucdt_nbesar_combined.json`, analisis: bandingkan $d_s$-plateau foliasi vs kontrol di $L{=}20$.

**Vonis:** $d_s$-foliasi$\to$4 & kontrol tidak ⟹ **#1 naik ke level-3**. Foliasi$\not\to$4 ⟹ **falsifikasi** tegas.

---

## Catatan

- **Swap tak perlu** — 64 GB RAM jauh di atas puncak (~40 GB dua-lengan-paralel). Bila ingin sabuk-pengaman: `sudo fallocate -l 8G /swap && sudo chmod 600 /swap && sudo mkswap /swap && sudo swapon /swap`.
- **Disk 20 GB**: conda+env ~2,5 GB, OS ~5 GB, output JSON kilobyte — cukup dengan margin besar.
- **Keamanan**: setelah kunci-SSH bekerja, pertimbangkan `PasswordAuthentication no` di sshd. Jangan pernah bagikan kunci-privat.
- **Biaya**: bila VPS ditagih per-jam, job selesai ~6–10 jam (paralel) → matikan/hapus setelah panen hasil.

---

*Dependensi terverifikasi dari impor modul: hanya `numpy` + `scipy` (sisanya stdlib). File: `tifpy_generative.py`, `tifpy_spectral.py`, `tifpy_simplicial.py`, `tifpy_kuhn.py`, `run_ucdt_nbesar.py` (~75 KB total). Amplop: peak RSS ~5,2 MB/1000-pentachora, $N_4{=}24L^4$, ~97 µs/percobaan.*