# Proposal Skripsi — Rekayasa Agen Evaluasi Heuristik Nielsen

Dian Kartika Putri (23/512622/PA/21892) · Ilmu Komputer UGM

## Struktur folder

```
proposal-skripsi/
├── main.tex              # pengaturan dokumen + halaman judul
├── frontmatter.tex       # intisari dan abstract
├── mainmatter.tex        # daftar \input untuk setiap bab
├── bab/
│   ├── bab1-pendahuluan.tex
│   ├── bab2-tinjauan-pustaka.tex
│   ├── bab3-metode.tex
│   ├── bab4-jadwal.tex
│   ├── daftar-pustaka.tex
│   └── lampiran.tex
├── figures/              # logo-ugm.png, gambar3-1.png ... gambar3-4.png
└── latexmkrc             # pengaturan kompilasi (hasil ke build/main.pdf)
```

## 1. Pasang LaTeX di Mac (sekali saja)

BasicTeX (sekitar 100 MB) cukup untuk proposal ini dan jauh lebih ringan daripada MacTeX penuh (sekitar 6 GB).

```bash
brew install --cask basictex
eval "$(/usr/libexec/path_helper)"      # atau tutup lalu buka lagi Terminal
sudo tlmgr update --self
sudo tlmgr install latexmk newtx fontaxes babel-indonesian titlesec \
  fvextra fancyvrb upquote lineno xstring pdflscape xurl caption \
  setspace booktabs float etoolbox
```

Kalau saat kompilasi muncul error `File 'xxx.sty' not found`, cari nama paketnya lalu pasang:

```bash
tlmgr search --global --file xxx.sty
sudo tlmgr install <nama-paket>
```

## 2. Salin gambar dari Overleaf

Masukkan lima berkas berikut ke folder `figures/` dengan nama yang sama persis:

- `logo-ugm.png`
- `gambar3-1.png`, `gambar3-2.png`, `gambar3-3.png`, `gambar3-4.png`

## 3. Kompilasi

```bash
cd skripsi-latex/proposal-skripsi
latexmk            # hasil: build/main.pdf
latexmk -pvc       # mode pantau: PDF dibuat ulang setiap kali berkas disimpan
latexmk -c         # hapus berkas sementara
```

### Di VS Code

Pengaturan LaTeX Workshop ada di folder `.vscode/` milik folder induk `skripsi-latex/`. Buka **folder `skripsi-latex`** (File → Open Folder), lalu pasang ekstensi **LaTeX Workshop** saat VS Code menyarankannya.

- Simpan berkas mana pun (Cmd+S) dan PDF akan dikompilasi ulang otomatis.
- Buka PDF di tab samping: Cmd+Option+V.
- Lompat dari teks ke posisinya di PDF: Cmd+Option+J. Dari PDF ke teks: Cmd+klik pada PDF.
- Error kompilasi muncul di panel **Problems** (Cmd+Shift+M).

## 4. Hubungkan ke GitHub

Repositori Git ada di folder induk `skripsi-latex/`, bukan di folder ini, supaya proposal dan naskah akhir berada dalam satu repositori tetapi folder terpisah. Petunjuknya ada di README folder induk.

## 5. Alur kerja sehari-hari

```bash
latexmk                                  # cek dulu bahwa naskah masih bisa dikompilasi
git add .
git commit -m "Bab III: perjelas siklus kerja agen"
git push
```

Setiap kali kamu push, GitHub Actions mengompilasi naskah secara otomatis. PDF-nya bisa diunduh dari tab **Actions** → pilih run terbaru → bagian **Artifacts** → `proposal-pdf`. Kalau kompilasi gagal, run tersebut ditandai merah dan log error-nya bisa dibaca di sana.

Tips: tulis pesan commit yang menyebut bagian yang diubah, misalnya `Lampiran A: sesuaikan dengan Bab I`. Riwayat ini nanti berguna saat menyusun matriks tanggapan revisi.
