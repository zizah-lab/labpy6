import math

# LATIHAN 1 - Ubah fungsi menjadi lambda
a = lambda x: x**2
b = lambda x, y: math.sqrt(x**2 + y**2)
c = lambda *args: sum(args) / len(args)
d = lambda s: "".join(set(s))   # sesuai modul (tanpa sorted)

# Tampilkan hasil
print("Hasil a(4) =", a(4))
print("Hasil b(3,4) =", b(3,4))
print("Hasil c(10,20,30,40) =", c(10,20,30,40))
print("Hasil d('programming') =", d("programming"))   # hasil berbeda tiap run, itu normal

