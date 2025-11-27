# Labotarium Pratikum 6

# Sub Rutin / Fungsi

## Latihan 
Latihan ini bertujuan untuk mengubah fungsi biasa menjadi fungsi anonymous (lambda) pada Python.
Lambda digunakan ketika diperlukan fungsi sederhana yang digunakan dalam waktu singkat tanpa harus mendefinisikan fungsi dengan def.

Pada latihan ini, terdapat empat fungsi awal yang harus diubah menjadi lambda:

1. Fungsi menghitung kuadrat
2. Fungsi menghitung jarak menggunakan rumus Pythagoras
3. Fungsi menghitung rata-rata
4. Fungsi menghapus karakter duplikat dalam string

### Kesimpulan

Lambda adalah fungsi tanpa nama yang ditulis secara singkat menggunakan sintaks:
lambda parameter: ekspresi

Lambda cocok digunakan untuk operasi sederhana dan cepat

Hasil fungsi lambda set() pada string berbeda setiap run karena tidak memiliki urutan elemen tetap

Latihan ini membantu memahami konsep fungsi dan penyederhanaan program


## Tugas Pratikum
### Deskripsi Program

Program ini adalah aplikasi sederhana untuk mengelola data nilai mahasiswa menggunakan konsep fungsi (function) dalam bahasa Python.
Program menyediakan menu untuk menambah, menampilkan, mengubah, dan menghapus data mahasiswa yang disimpan dalam struktur dictionary.

Program dibuat untuk memenuhi tugas Praktikum 6 – Sub Rutin / Fungsi, dengan memanfaatkan fungsi:

1. tambah() – menambah data mahasiswa
2. tampilkan() – menampilkan seluruh daftar data
3. ubah(nama) – mengubah nilai mahasiswa berdasarkan nama
4. hapus(nama) – menghapus data berdasarkan nama

### Kesimpulan

Dari praktikum ini dapat disimpulkan bahwa:

Fungsi memungkinkan program menjadi lebih rapi, modular, dan mudah dikembangkan.

Struktur data dictionary efektif digunakan untuk menyimpan data dinamis.

Menu berbasis fungsi memudahkan pengguna dalam mengelola data input.

# Flowchart
~~~
+--------+
| Start  |
+--------+
     |
     v
+-----------------+
| Tampilkan Menu  |
+-----------------+
     |
     v
+-----------------+
| Input Pilihan   |
+-----------------+
     |
     v
+-------------------------+
| Pilihan? (1/2/3/4/5)    |
+-------------------------+
   |     |      |      |
   |     |      |      |
   v     v      v      v
Tambah Tampil  Ubah   Hapus
 (1)     (2)    (3)    (4)
   \      |      /      /
    \     |     /      /
     \    |    /      /
      v   v   v      v
   +-------------------+
   | Kembali ke Menu   |
   +-------------------+
             |
             |
            (Jika 5)
             v
         +--------+
         |  End   |
         +--------+
~~~
