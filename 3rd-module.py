def batas(materi):
    print(f'==================== {materi} ====================')

def space():
    print()


'''
Horrayyyy!!!
Akhirnya selesai tipe data...
Oke di modul ketiga saya akan mempelajari tentang Ekspresi
Jadi ekspresi adalah gabungan dari satu atau lebih Operan dan Operator
5x-4=7
"5x-4" = ekspresi
"5x", "4", dan "7" = Suku Bilangan

Oiya, Apa itu Operan dan Operator?
    - Operan adalah konstanta, variable, dan lainnya. intinya angka/objek yang digunakan dalam operasi
    - Operator, ini ibarat adalah alatnya... misalnya seperti tambah, kurang, kali, bagi, floor division, modulo, dan lainnya
'''

batas('Contoh Ekspresi')
space()

x = 6
y = 7
hasil = x * y
print(f'hasil dari {x} * {y} = {hasil}')
space()

xlist = "Dika"
ylist = "Mahendra"
nama = xlist + ylist
print(nama)
space()

batas('Jenis-jenis Ekspresi')
batas('Bedasarkan Operan dan Operator nya')
space()

"Binary/Biner"
xbin = 45
hasil = xbin % 5
print(hasil)

"Urnary/Uner"
xurn = 15
xurn += 13
print(xurn)
space()

batas('Berdasarkan Tipe Data yang Dihasilkan')
space()

"Operasi Aritmetika"
"(angka) (operator) (angka) = (angka)"
atmk = 5 + 7
print(f'hasil dari 5 + 7 = {atmk}')
space()
'''
5 = angka
+ -> operatornya
7 = angka
atmk (12) = angka 
'''

"Operasi Realsional"
"(angka/apapun) (operator) (angka/apapun) = (boolean)"
rlsn = 7 > 8
print(f'Apakah 7 > 8? \nJawabannya {rlsn}')
space()

"Operasi Logika"
"(Bool) (Operasi) (Bool) = (Bool)"
lgk = True or False
print(lgk)
