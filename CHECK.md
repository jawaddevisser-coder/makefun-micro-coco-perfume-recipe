# CHECK — tes lokal gaya grader

Metode: entry disalin ke folder temp, folder entry di-chmod 0555 dan
file di dalamnya 0444 (read-only), lalu `main.py` dijalankan sebagai
user `nobody` dari cwd `/` sebanyak dua kali dengan
`MAKEFUN_OUTPUT_DIR` menunjuk folder temp writable yang sama.

Hasil:
- Run 1: exit 0; `entry.txt` tercipta, mode 644, ukuran 690 byte.
- Run 2: exit 0 ke output yang sama.
- `cmp` run 1 vs run 2: byte-identical.
- Isi: 690 karakter UTF-8 (termasuk newline akhir), di dalam batas
  gerbang 1–800 karakter.
- sha256 entry.txt: 55f32565beb2233236c92ca38043822212bcb57dfa4e7b7eed99ad57d2118f65
- Folder temp dibersihkan setelah tes.

Catatan: percobaan pertama gagal membuka main.py karena folder temp
`mktemp -d` berizin 0700 sehingga `nobody` tidak bisa masuk; setelah
folder temp di-chmod 0755 (folder entry tetap 0555, file 0444) kedua
run lolos seperti di atas.
