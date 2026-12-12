'''
Ini adalah project pertama saya untuk menguji pemahaman saya
Yang sudah saya pelajari yaitu
    1. Percabangan
    2. Perulangan
    3. Mengolah Data
    4. Array

Project ini adalah akan seperti suatu sistem hotel yang sederhana (saya jurusan perbotelan, btw)
'''

people = {
        'admin' : {
            'name' : 'Dika',
            'email' : 'dikadikaadmin@gmil.com',
            'password' : 'aku admin dan kau member'
            }
        }

print("============================================================")
print("======================== DIKA HOTEL ========================")
print("============================================================")
print()
print('Welcome to DIKA HOTEl \nMay I assist you today?')
inpuyHelp = int(input('1. Register \n2. Login \n3. Take a look our rooms'))

def resgister(nama, akun, password):
    print('Lets start make your account')
    nama = ('May I get your name? \n')
    akun = input('Please put your email address \n>> ')
    password = input('Add your password \n')
    people['user'].append(nama, akun, password)
    return nama, akun, password

def login





