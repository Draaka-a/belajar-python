def batas(materi):
    print(f'==================== {materi} ====================')

def space():
    print()

'''
Di modul kedua kita akan mempelajari tentang abstraksi data.
Apa itu abstraksi data? Dan kenapa itu penting?
Abstraksi data merupakan kemampuan dalam memahami maksud dari data yang dibarikan. Kenapa penting?
Misalnya kita diberi data yaitu sebuah angka 20, kita pastinya ga tau maksudnya karena ada banyak interpretasi, apakah itu umur? atau suhu? maupun jumlah suatu barang? Kita belum mengetahuinya
Tapi jika kita tulis menjadi '20 buah' kita tau itu adalah jumlah benda.
'''

'''
Ada beberapa jenis tipe data,
mulai dari Primitif Data Types, dan Collection Data Types
'''

batas('Primitif Data Types')
batas('Tipe Data Angka')
space()

'''
Kita mulai dari angka.
Biasanya kita tau angka yaaa angka...
Tapi python membagi menjadi beberapa jenis lagi.
Ada integer, Float, dan Complex.
Tetapi untuk saat ini tipe data complex perlu untuk dikenal tapi tidak dipelajari mendalam
'''

'INTEGER'
x = 26
print('x = 26 tipe datanya adalah:')
print(type(x))
print(x)
print(id(x))
x = 34 
print(x)
print(id(x))
space()

'FLOAT'
y = 3.14159
print('y = 3.14159 tipe datanya adalah:')
print(type(y))
space()

'COMPLEX'
z = 1+2j 
print('z = 1+2j tipe datanya adalah:')
print(type(z))
space()

batas('Tipe Data Boolean')
space()

'''
Santai...
Ini bukan bool jmk48
Boolean/Bool di Python itu menunjukkan nilai True atau False.
Ada beberapa hal yang merepresentasikan False di Bool
1. None dan False
2. Seluruh nilai 0 (0, 0.0, Fraction(0), dan lainnya)
3. Sesuatu yang kosong, misalnya:
    - ()
    - {}
    - []
    - dan lainnya
'''

benar = True 
print(benar)
benar = bool(1) 
print(benar)
space()

salah = False 
print(salah)
salah = bool(0)
print(salah)
salah = bool([])
print(salah)
space()

batas('Tipe Data String')
'''
Eitssss...
String disini bukan jaring yaaa...
Di python string adalah tipe data untuk bilang bahwa itu tulisan.
Itulah makanya ada meme '1' == 1 hasilnya false.
Karena yang dibandingkan adalah 1 yang bertipe data string, dengan 1 yang bertipe data integer 
'''

nama = 'Dika'
print("nama = 'Dika' tipe datanya adalah:")
print(type(nama))
space()
