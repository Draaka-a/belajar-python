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

'Bukan hanya itu, ada beberapa cara membuat/memanggil string'

"""
Membuat string multi-line
String multi-line bisa dibuat dengan 3 single quote ('''...''')
"""

'''
Atau bisa juga menggunakan 3 double quote ("""...""")
Penggunaannya tergantung text yang akan kalian tulis
'''

salam = '''Haloowww...
Nama saya Dika.
Saya jurusan perhotelan yang tertarik pada AI/ML'''
print(salam)
space()

'''
Nah ternyata string itu adalah urutan karakter.
Jadi karakternya bisa diakses menggunakan indexing
Ingat yaa, index dimulai dari 0 
'''

print("nama = 'Dika' index [2] nya adalah ")
print(nama[2])
space()

'''
Tetapi, string tidak bisa diubah dengan indexing atau imumtable 
'''

# nama[4] = 'J'
# print(nama)
#
# '''
# Traceback (most recent call last):
#   File "/home/dikamahendra/projects/belajar-python/2nd-modul.py", line 132, in <module>
#     nama[4] = 'J'
#     ~~~~^^^
# TypeError: 'str' object does not support item assignment
#
# '''

'''
String juga bisa diakses menggunakan slicing
'''

print(nama[2:4])
space()

'''
Dan masih banyak lagi string yang ada...
Bisa kalian lihat di https://docs.python.org/3/library/string.html
'''

batas('Collection Data Type')
batas('List')
space()

'''
Collection Data Type adalah tipe data yang dapat memiliki lebih dari satu data
Cara mendeklarasikan list sangat mudah, tinggal buat "variable = []"
List juga sama menggunakan indexing dari 0. Rumus slicing:
variable[mulai:akhir:langkah]
'''

car_list = ['Corvette', 'Lamborghini', 'BMW', 'Porsche', 'Mercedes-Benz']
print(car_list)

'Cara Indexing'
print('index [2] pada "car_list" adalah:')
print(car_list[2])
space()

'Cara Slicing'
print('urutan dari index 0 sampai akhir dengan 2 langkah adalah:')
print(car_list[0:5:2])
space()

batas('Tuple')
space()

'''
Tuple secara singkat adalah list yang immutable
Umumnya tuple digunakan untuk sekali deklarasi dan dapat di eksekusi lebih cepat
Cara mendeklarasikan tuple sangat mudah yaitu dengan "()"
'''

my_data = ('Dika', 16, 'Sasbama', 'Indonesia', True)
print(my_data)
print(f'tipe data dari variable "my_data" adalah \n{type(my_data)}')
space()

'''
Tuple juga memiliki cara indexing dan splicing yang sama.
Yang tidak sama adalah Tuple immutable
'''

print(my_data[3])
print(my_data[0:5:3])
'''
my_data[0] = 35

Output:
    Traceback (most recent call last):
  File "/home/dikamahendra/projects/belajar-python/2nd-modul.py", line 201, in <module>
    my_data[0] = 35
    ~~~~~~~^^^
TypeError: 'tuple' object does not support item assignment
'''
space()

batas('Set')
space()

'''
Set adalah tipe data yang tidak memiliki urutan.
Ada beberapa kemiripan Set dengan Tuple:
    1. Set dan Tuple sama sama tidak bisa diubah (ini aja sih sebenrnya)
Seperti yang sudah disebutkan tadi, tipe data Set tidak memiliki urutan,
jadi kita tidak bisa melakukan indexing pada Set 
Cara membuat set adalah dengan menggunakan "{}"

Set biasa digunakan jika kalian ingin menghilangkan data duplikasi dengan cepat
Sebaliknya, jika memerlukan data yang berurutan, Set wajib dihindari karena bersifat tidak berurutan
'''

xset = {1, 2, 3, 6, 4, 5}
print(xset)
print(type(xset))
space()

'''
xset[0] = 7

Output:
TypeError: 'set' object does not support item assignment
'''

'''
print(xset[3])

Output:
TypeError: 'set' object is not subscriptable
'''

'''
Dalam modul ini, ada 2 method yang ditunjukkan dalam Set
    1. .union (Gabungan 2 data dan menghilangkan data duplikat)
    2. .intersection (irisan)
'''

yset = {1, 2, 3, 4, 5, 67}
zset = {67, 8, 9, 10}

union_hasil = yset.union(zset)
print(union_hasil)
space()

intsct_hasil = yset.intersection(zset)
print(intsct_hasil)
space()

batas('Dictionary')
space()

'''
Kamus??
Hahaha, Dictionary... Itu adalah salah satu tipe data di Python
Dan secara perilaku, emang mirip kamus...
karena di python Dictionary itu adalah kumpulan key-value yang tidak berurutan (inget seperti tipe data apa?)
Kalo dikamus isinya
    Konnichiwa : Halo, Selamat Siang
Dictionary di python juga sama:
'''

'''my_data = ('Dika', 16, 'Sasbama', 'Indonesia', True)'''
xdict = {
        'Nama' : nama,
        'Umur' : 16,
        'Country' : my_data[3]
        }

print(xdict)
space()

xdict['School'] = my_data[2]
print(xdict)
space()

xdict['My Location'] = 'Not Found'
print(xdict)
space()

xdict['Nama'] = "Dika Mahendra"
print(xdict)
space()

ask = input('What you wanna know? \n1. Name \n2. Age \n3. Country \n4. School \n5. location \n>>')
ask = int(ask)

if ask == 1:
    print(xdict['Name'])
elif ask == 2:
    print(xdict['Umur'])
elif ask == 3:
    print(xdict['Country'])
elif ask == 4:
    print(xdict['Nama'])
elif ask == 5:
    print(xdict['My Location'])
else:
    print('Alright then, continue the code')


