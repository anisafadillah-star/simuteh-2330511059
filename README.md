## SIMUTEH – Sistem Identifikasi Penyakit Daun Teh

Repository ini merupakan proyek praktikum mata kuliah Computer Vision dengan studi kasus SIMUTEH, yaitu sistem bantu penyortiran daun teh berdasarkan kondisi bercak pada permukaan daun.

## Tujuan Proyek

SIMUTEH dikembangkan untuk membantu mengidentifikasi kondisi daun teh melalui pengolahan citra digital. Sistem dirancang untuk mengelompokkan daun teh ke dalam tiga kategori:

- Sehat
- Bercak Ringan
- Bercak Berat

Sistem juga dirancang untuk menghitung persentase area bercak pada daun.

## Teknologi yang Digunakan

- Python
- OpenCV
- NumPy
- Matplotlib
- Scikit-image
- Pandas
- Pillow
- Google Colab

## Struktur Repository

simuteh-2330511059/
├── data/
│   └── sintetis/
├── notebook/
│   ├── B1_lingkungan.ipynb
│   ├── B2_citra_warna.ipynb
│   ├── B3_histogram.ipynb
│   ├── B4_penapisan.ipynb
│   └── B5_praproses.ipynb
├── src/
│   ├── buat_dataset_sintetis.py
│   ├── utils_cv.py
│   └── praproses.py
├── hasil/
├── laporan/
├── requirements.txt
└── README.md

## Dataset

Dataset yang digunakan merupakan dataset sintetis sebanyak 60 citra daun teh dengan tiga kategori kondisi daun dan beberapa variasi pencahayaan.

## Identitas

- Nama: Anisa Fadillah Maulana
- NIM: 2330511059
- Kelas: 7B
- Mata Kuliah: Computer Vision
