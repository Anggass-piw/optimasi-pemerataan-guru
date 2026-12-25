# optimasi-pemerataan-guru

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Pendidikan-3B82F6?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Optimasi pemerataan guru dengan MILP: memindahkan guru dari sekolah surplus dan menambah guru baru ke sekolah defisit, peta defisit, dan ekspor rekomendasi.

![Preview optimasi-pemerataan-guru](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
