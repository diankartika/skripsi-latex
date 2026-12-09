# Naskah Skripsi — Dian Kartika Putri

Repositori ini memuat semua naskah LaTeX skripsi. Setiap naskah punya foldernya sendiri dan dikompilasi terpisah.

```
skripsi-latex/
├── .github/workflows/build.yml   # GitHub mengompilasi semua naskah setiap push
├── .vscode/                      # pengaturan LaTeX Workshop untuk semua naskah
├── .gitignore
├── proposal-skripsi/             # proposal (lihat README di dalamnya)
└── skripsi/                      # naskah akhir (nanti)
```

## Menambah naskah baru (misalnya naskah akhir)

1. Buat folder baru, misalnya `skripsi/`, berisi `main.tex` dan `latexmkrc` (salin dari `proposal-skripsi/`).
2. Di setiap berkas bab dalam folder itu, tulis `% !TEX root = ../main.tex` pada baris pertama.
3. Tambahkan nama foldernya ke `matrix.project` di `.github/workflows/build.yml`, misalnya `[proposal-skripsi, skripsi]`.

PDF hasil GitHub Actions ada di tab **Actions** → run terbaru → **Artifacts** (`proposal-skripsi-pdf`, `skripsi-pdf`, dan seterusnya).

## Menghubungkan ke GitHub (sekali saja)

Buat repositori **Private** di GitHub, misalnya `skripsi-latex`, tanpa mencentang "Add a README". Lalu jalankan dari folder `skripsi-latex`:

```bash
git init            # lewati kalau folder ini sudah menjadi repositori Git
git add .
git commit -m "Proposal revisi pascaseminar"
git branch -M main
git remote add origin https://github.com/<username>/skripsi-latex.git
git push -u origin main
```

Setelah itu, setiap revisi cukup: simpan → commit → push, baik lewat Terminal maupun panel Source Control di VS Code.
