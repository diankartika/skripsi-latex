import json, sys, pandas as pd
sys.path.insert(0, '/home/claude/kaggle_pkg/data')
import prompts as P, prompt_addon as A

def tex(s):
    rep = {'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\^{}'}
    s = ''.join(rep.get(c, c) for c in str(s))
    return s.replace('"', "''").replace('—', '--').replace('–', '--').replace('·','--')

def num(x, d=3):
    s = f"{x:.{d}f}".replace('.', ',')
    return s.replace('-', '$-$') if s.startswith('-') else s

V = lambda t: "\\begin{Verbatim}[breaklines=true,breakanywhere=true,numbers=none,xleftmargin=0pt]\n" + t.rstrip() + "\n\\end{Verbatim}\n"
out = []
w = out.append

# ---------- A
w(r"\lampiran{A}{Teks \textit{Prompt} yang Digunakan}" + "\n")
w(r"""Lampiran ini memuat teks \asing{prompt} versi \kode{farias-en-v1.0}, yaitu terjemahan bahasa Inggris dari \asing{prompt} Farias et al. (2026). Teks diberikan apa adanya karena perubahan satu kata pun dapat mengubah keluaran model. Susunan pesan pengguna untuk setiap strategi dijelaskan pada Tabel~\ref{tab:prompt}.

\subsection*{A.1 Pesan sistem}
""")
w(V(P.SYSTEM_PROMPT.replace('. ', '.\n')))
w("\\subsection*{A.2 Tugas dan daftar heuristik (semua strategi)}\n")
w(V(P.TASK))
w("\\subsection*{A.3 Contoh \\textit{few-shot} (strategi FS)}\n")
w(V(P.FEW_SHOT_EXAMPLE))
w("\\subsection*{A.4 Instruksi penalaran bertahap (strategi CoT)}\n")
w(V(P.COT_INSTRUCTION))
w("\\subsection*{A.5 Format keluaran (semua strategi)}\n")
w(V("## Output format:\n" + P.OUTPUT_FORMAT))
w("\\subsection*{A.6 Tambahan pada varian farias\\_instrumen}\n")
w(r"""Pada varian farias\_instrumen, kartu konteks dan instrumen berikut disisipkan setelah daftar heuristik. Isinya adalah terjemahan bahasa Inggris dari aturan dan instrumen yang dibaca anotator (Lampiran~B), tanpa contoh temuan.
""")
w(V(A.context_card({'title':'<judul>','page_description':'<deskripsi>','target_users':'<target pengguna>','user_goal':'<tujuan pengguna>','capture_settings':'<pengaturan pengambilan>'})))
w(V(A.INSTRUMENT_EN))

# ---------- B
h = json.load(open('/tmp/ins/h.json'))
w("\\clearpage\n" + r"\lampiran{B}{Instrumen Anotasi}" + "\n")
w(r"""Instrumen anotasi versi 1.0 ditampilkan kepada anotator dalam bahasa Indonesia ragam santai agar mudah dipahami oleh anotator dengan latar belakang beragam. Teks pada Tabel~\ref{tab:instrumen} disalin apa adanya dari konfigurasi web anotasi. Selain pertanyaan dan daftar periksa, web anotasi juga menampilkan penjelasan singkat dan satu contoh temuan generik untuk setiap heuristik.

Status yang dapat dipilih adalah ``Ada masalah'' (tandai area dan tulis temuannya), ``Aman'' (sudah dicek dan tidak ditemukan masalah), dan ``Nggak bisa dinilai'' (membutuhkan klik atau interaksi). Tingkat keparahan mengikuti skala 1 (kosmetik), 2 (minor), 3 (mayor), dan 4 (kritis). Setiap temuan wajib disertai kotak pembatas dan deskripsi masalah minimal 10 karakter.

\begingroup\small\setlength{\tabcolsep}{4pt}
\begin{longtable}{@{}p{2.3cm}p{4.5cm}p{6.4cm}@{}}
\caption{Pertanyaan, daftar periksa, dan panduan status TBD pada instrumen anotasi}\label{tab:instrumen}\\
\toprule
\textbf{Heuristik} & \textbf{Pertanyaan} & \textbf{Daftar periksa dan panduan TBD} \\
\midrule
\endfirsthead
\multicolumn{3}{l}{\small Tabel \thetable\ (lanjutan)}\\
\toprule
\textbf{Heuristik} & \textbf{Pertanyaan} & \textbf{Daftar periksa dan panduan TBD} \\
\midrule
\endhead
\bottomrule
\endlastfoot
""")
for x in h:
    checks = ''.join(f"\\textbullet~{tex(c)}\\newline " for c in x['checks'])
    notes = ''.join(f"\\textbullet~{tex(c)}\\newline " for c in x.get('notes', []))
    w(f"{x['code']} \\newline \\textit{{{tex(x['name'])}}} & {tex(x['question'])} & {checks}{notes}\\textit{{TBD:}} {tex(x['notAssessableHint'])} \\\\\n\\midrule\n" if x['id']<10 else
      f"{x['code']} \\newline \\textit{{{tex(x['name'])}}} & {tex(x['question'])} & {checks}{notes}\\textit{{TBD:}} {tex(x['notAssessableHint'])} \\\\\n")
w("\\end{longtable}\\endgroup\n")

# ---------- C
s = pd.read_csv('/home/claude/kaggle_pkg/data/screens.csv').set_index('id')
w("\\clearpage\n" + r"\lampiran{C}{Contoh Kartu Konteks}" + "\n")
w(r"""Kartu konteks ditampilkan kepada anotator di samping tangkapan layar dan disisipkan ke \asing{prompt} varian farias\_instrumen. Dua contoh kartu konteks disajikan pada Tabel~\ref{tab:kartu}. Tangkapan layar s006 ditampilkan pada Gambar~\ref{fig:contoh-data}, sedangkan tangkapan layar s068 ditampilkan pada Gambar~\ref{fig:temuan}.

\begingroup\small
\begin{longtable}{@{}p{3.0cm}p{10.2cm}@{}}
\caption{Contoh kartu konteks tangkapan layar s006 dan s068}\label{tab:kartu}\\
\toprule
\textbf{Kolom} & \textbf{Isi} \\
\midrule
\endfirsthead
\toprule
\textbf{Kolom} & \textbf{Isi} \\
\midrule
\endhead
\bottomrule
\endlastfoot
""")
lab = [('title','Judul'),('page_description','Deskripsi halaman'),('user_goal','Tujuan pengguna'),('target_users','Target pengguna'),('capture_settings','Pengaturan pengambilan')]
for i in ['s006','s068']:
    w(f"\\multicolumn{{2}}{{@{{}}l}}{{\\textbf{{Tangkapan layar {i} (batch {s.loc[i,'batch']})}}}} \\\\\n")
    for k,l in lab:
        w(f"{l} & {tex(s.loc[i,k])} \\\\\n")
    if i=='s006': w("\\midrule\n")
w("\\end{longtable}\\endgroup\n")

# ---------- D
w("\\clearpage\n" + r"\lampiran{D}{Skema Basis Data Web Anotasi}" + "\n")
w(r"""Skema basis data web anotasi dirangkum pada Tabel~\ref{tab:skema}. Seluruh tabel berada pada skema \kode{public} PostgreSQL di Supabase dan dilindungi \asing{Row Level Security}. Kolom bertanda (K) adalah kunci primer.

\begingroup\small
\begin{longtable}{@{}p{4.6cm}p{8.7cm}@{}}
\caption{Tabel dan kolom pada basis data web anotasi}\label{tab:skema}\\
\toprule
\textbf{Tabel} & \textbf{Kolom dan keterangan} \\
\midrule
\endfirsthead
\toprule
\textbf{Tabel} & \textbf{Kolom dan keterangan} \\
\midrule
\endhead
\bottomrule
\endlastfoot
\kode{annotators} & \kode{email} (K, huruf kecil), \kode{display\_name}, \kode{active}, \kode{created\_at}. Daftar email yang diizinkan masuk. \\
\kode{screens} & \kode{id} (K), \kode{image\_url}, \kode{title}, \kode{page\_description}, \kode{capture\_settings}, \kode{user\_goal}, \kode{target\_users}, \kode{batch}, \kode{source}, \kode{is\_gold}, \kode{created\_at}. Kolom \kode{source} dan \kode{is\_gold} tidak dapat dibaca anotator. \\
\kode{assignments} & \kode{annotator\_email} dan \kode{screen\_id} (K), \kode{order\_idx} (urutan acak), \kode{started\_at}, \kode{submitted\_at}, \kode{active\_ms}. \\
\kode{consents} & \kode{annotator\_email} (K), \kode{consent\_version}, \kode{consented\_at}. \\
\kode{heuristic\_responses} & \kode{annotator\_email}, \kode{screen\_id}, dan \kode{heuristic} (K), \kode{status} (\kode{ada\_masalah}, \kode{aman}, atau \kode{tidak\_bisa\_dinilai}), \kode{instrument\_version}, \kode{updated\_at}. \\
\kode{findings} & \kode{id} (K, UUID), \kode{annotator\_email}, \kode{screen\_id}, \kode{heuristic}, \kode{bbox} (JSON ternormalisasi 0--1), \kode{element}, \kode{problem}, \kode{severity} (1--4), \kode{instrument\_version}, \kode{created\_at}, \kode{updated\_at}. \\
\midrule
\multicolumn{2}{@{}l}{\textbf{Fungsi}} \\
\kode{start\_screen} & Mencatat waktu mulai pengerjaan tangkapan layar. \\
\kode{add\_active\_time} & Menambah waktu aktif, dibatasi 120.000 ms per panggilan. \\
\kode{submit\_screen} & Memvalidasi kelengkapan, mencatat waktu kirim, dan mengunci jawaban (Kode Program~\ref{kode:submit}). \\
\kode{can\_edit\_screen} & Memeriksa apakah jawaban masih dapat diubah (belum dikirim). \\
\kode{admin\_assign\_batch} & Menugaskan satu batch kepada daftar anotator dengan urutan acak per anotator. \\
\end{longtable}\endgroup
""")

# ---------- E
w("\\clearpage\n" + r"\lampiran{E}{Daftar Tangkapan Layar Data Utama}" + "\n")
w(r"""Daftar 75 tangkapan layar data utama disajikan pada Tabel~\ref{tab:daftar75}. Kolom ``Cara'' menunjukkan cara pengambilan, yaitu V (\asing{viewport} tanpa \asing{scroll}), S (\asing{viewport} setelah \asing{scroll}), dan P (halaman penuh).

\begingroup\small\setlength{\tabcolsep}{4pt}
\begin{longtable}{@{}lp{6.8cm}p{2.8cm}cc@{}}
\caption{Daftar tangkapan layar data utama}\label{tab:daftar75}\\
\toprule
\textbf{ID} & \textbf{Judul} & \textbf{Kelompok situs} & \textbf{Batch} & \textbf{Cara} \\
\midrule
\endfirsthead
\multicolumn{5}{l}{\small Tabel \thetable\ (lanjutan)}\\
\toprule
\textbf{ID} & \textbf{Judul} & \textbf{Kelompok situs} & \textbf{Batch} & \textbf{Cara} \\
\midrule
\endhead
\bottomrule
\endlastfoot
""")
g = pd.read_csv('/home/claude/agregator/data/screens_75.csv').set_index('id')
def cara(t):
    t=t.lower()
    if 'halaman penuh' in t or 'full' in t: return 'P'
    if 'setelah' in t: return 'S'
    return 'V'
cnt={}
for i in s.index:
    c=cara(s.loc[i,'capture_settings']); cnt[(s.loc[i,'batch'],c)]=cnt.get((s.loc[i,'batch'],c),0)+1
    w(f"{i} & {tex(s.loc[i,'title'])} & {tex(g.loc[i,'site_group'])} & {s.loc[i,'batch']} & {c} \\\\\n")
w("\\end{longtable}\\endgroup\n")
print('cara per batch', sorted(cnt.items()), file=sys.stderr)

# ---------- F
e = pd.read_csv('/home/claude/agregator/hasil/E1_farias12_baseline.csv')
w("\\clearpage\n" + r"\lampiran{F}{Hasil Lengkap pada Data Uji Pembanding}" + "\n")
w(r"""Hasil seluruh konfigurasi pada data uji pembanding (12 antarmuka $\times$ 10 heuristik = 120 pasangan, 37 positif) disajikan pada Tabel~\ref{tab:e1lengkap}. Selang kepercayaan 95\% dihitung dengan \asing{bootstrap} berkelompok per antarmuka. Tiga baris pertama adalah hasil LLM \asing{proprietary} yang dilaporkan Farias et al. (2026) dan dihitung ulang dari keputusan per antarmuka.

\begingroup\footnotesize\setlength{\tabcolsep}{3pt}
\begin{longtable}{@{}p{3.8cm}rrrrcccc@{}}
\caption{Hasil seluruh konfigurasi pada data uji pembanding}\label{tab:e1lengkap}\\
\toprule
\textbf{Metode} & \textbf{TP} & \textbf{FP} & \textbf{FN} & \textbf{TN} & \textbf{P} & \textbf{R} & \textbf{F1} & \textbf{$\kappa$ [CI 95\%]} \\
\midrule
\endfirsthead
\multicolumn{9}{l}{\small Tabel \thetable\ (lanjutan)}\\
\toprule
\textbf{Metode} & \textbf{TP} & \textbf{FP} & \textbf{FN} & \textbf{TN} & \textbf{P} & \textbf{R} & \textbf{F1} & \textbf{$\kappa$ [CI 95\%]} \\
\midrule
\endhead
\bottomrule
\endlastfoot
""")
MN={'qwen3vl4b':'Qwen3-VL','gemma3_4b':'Gemma 3','phi4mm':'Phi-4-mm'}
ST={'zs':'ZS','fs':'FS','cot':'CoT'}
def nama(m):
    if m.startswith('LLM'):
        return 'LLM Farias et al., ' + m.split('(')[1].split(',')[0].replace('COT','CoT')
    if m.startswith('voting'):
        v,st = m.split('|')[1].strip(), m.split('|')[2]
        return f"\\textit{{Voting}} 2/3, {tex(v)}, {ST[st]}"
    a,b,c=m.split('|'); return f"{MN[a]}, {tex(b)}, {ST[c]}"
def ci(x):
    a,b=x.strip('[]').split(','); return f"[{num(float(a))}; {num(float(b))}]"
prev=None
for _,r in e.iterrows():
    grp = 'L' if r.metode.startswith('LLM') else ('V' if r.metode.startswith('voting') else 'K')
    if prev and grp!=prev: w("\\midrule\n")
    prev=grp
    w(f"{nama(r.metode)} & {r.TP} & {r.FP} & {r.FN} & {r.TN} & {num(r.precision)} & {num(r.recall)} & {num(r.F1)} & {num(r.kappa)} {ci(r.kappa_ci95)} \\\\\n")
w("\\end{longtable}\\endgroup\n")

# ---------- G
k = pd.read_csv('/home/claude/agregator/hasil/analisis_label/A2_kappa_model_per_anotator.csv')
w("\\clearpage\n" + r"\lampiran{G}{Kesepakatan Setiap Konfigurasi dengan Setiap Anotator}" + "\n")
w(r"""Cohen's kappa biner setiap konfigurasi terhadap setiap anotator pada data utama disajikan pada Tabel~\ref{tab:kappaanotator}. Setiap kolom dihitung hanya pada tangkapan layar yang dinilai anotator tersebut, yaitu 25 tangkapan layar untuk A, B, D, E, G, dan H, serta 20 tangkapan layar untuk I. Nilai ini merupakan dasar perhitungan $\bar{\kappa}_c$ pada Persamaan~\eqref{eq:evaluator} dan Gambar~\ref{fig:evaluator}.

\begingroup\footnotesize\setlength{\tabcolsep}{3.5pt}
\begin{longtable}{@{}p{4.0cm}rrrrrrr@{}}
\caption{Cohen's kappa setiap konfigurasi terhadap setiap anotator}\label{tab:kappaanotator}\\
\toprule
\textbf{Konfigurasi} & \textbf{A} & \textbf{B} & \textbf{I} & \textbf{G} & \textbf{D} & \textbf{H} & \textbf{E} \\
\midrule
\endfirsthead
\multicolumn{8}{l}{\small Tabel \thetable\ (lanjutan)}\\
\toprule
\textbf{Konfigurasi} & \textbf{A} & \textbf{B} & \textbf{I} & \textbf{G} & \textbf{D} & \textbf{H} & \textbf{E} \\
\midrule
\endhead
\bottomrule
\endlastfoot
""")
cols = ['A (senior)','B (mid)','I (mid)','G (senior)','D (mid)','H (mid)','E (junior)']
def nama2(m):
    if m.startswith('voting'):
        rest=m.split('|',1)[1].strip(); v,st=rest.split('|'); return f"\\textit{{Voting}} 2/3, {tex(v.strip())}, {ST[st]}"
    a,b,c=m.split('|'); return f"{MN[a]}, {tex(b)}, {ST[c]}"
order = [f"{m}|{v}|{st}" for m in MN for v in ['farias','farias_instrumen'] for st in ['zs','fs','cot']]
order += [f"voting 2/3 | {v}|{st}" for v in ['farias','farias_instrumen'] for st in ['zs','fs','cot']]
k = k.set_index('penilai')
for i,m in enumerate(order):
    if m not in k.index: print('MISSING',m,file=sys.stderr); continue
    if i in (6,12,18): w("\\midrule\n")
    w(nama2(m) + ''.join(f" & {num(k.loc[m,c])}" for c in cols) + " \\\\\n")
w("\\end{longtable}\\endgroup\n")

open('/home/claude/skripsi/lampiran_auto.tex','w').write(''.join(out))
print(k.index.tolist()[:3], file=sys.stderr)
