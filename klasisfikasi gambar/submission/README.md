# Proyek Klasifikasi Gambar Digits

Submission ini membuat model CNN untuk klasifikasi gambar digit 0-9 menggunakan dataset `sklearn.datasets.load_digits`.

## Ringkasan

- Jumlah gambar: 1.797
- Jumlah kelas: 10
- Split data: 70% train, 15% validation, 15% test
- Arsitektur: `Sequential` dengan `Conv2D`, `MaxPooling2D`, `Dense`, dan `Dropout`
- Akurasi training: 0.9992
- Akurasi testing: 0.9889

## Struktur

```text
submission/
â”œâ”€â”€ tfjs_model/
â”œâ”€â”€ tflite/
â”‚   â”œâ”€â”€ model.tflite
â”‚   â””â”€â”€ label.txt
â”œâ”€â”€ saved_model/
â”œâ”€â”€ plots/
â”‚   â”œâ”€â”€ accuracy.png
â”‚   â””â”€â”€ loss.png
â”œâ”€â”€ notebook.ipynb
â”œâ”€â”€ README.md
â””â”€â”€ requirements.txt
```

## Bukti Inferensi

Inferensi TFLite berhasil dijalankan pada satu gambar test.

- Prediksi: 6
- Confidence: 1.0000
- Status TFJS: Exported manually because tensorflowjs is unavailable (No module named 'tensorflowjs').
