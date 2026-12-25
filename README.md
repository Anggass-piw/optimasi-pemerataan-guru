# optimasi-pemerataan-guru

Optimasi pemerataan guru dengan MILP: memindahkan guru dari sekolah surplus dan menambah guru baru ke sekolah defisit, peta defisit, dan ekspor rekomendasi.

## Struktur Proyek

```
optimasi-pemerataan-guru/
├── .gitignore
├── requirements.txt
├── data/
│   ├── guru_existing.csv
│   ├── school_needs.csv
├── src/
│   ├── assignment_solver.py
│   ├── deficit_heatmap.py
│   ├── export_rekomendasi.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/export_rekomendasi.py
python src/deficit_heatmap.py
```

Rekomendasi tersimpan di `rekomendasi_guru.csv` dan `ringkasan_pemerataan.csv`; peta di `deficit_guru.png`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
