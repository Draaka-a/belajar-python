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
        'Dika Mahendra' : {
            'first name' : 'Dika',
            'last name' : 'Mahendra',
            'email' : 'dikadikaadmin@gmail.com',
            'password' : 'aku admin dan kau member'
            }
        }

print("============================================================")
print("======================== DIKA HOTEL ========================")
print("============================================================")
print()
print('Welcome to DIKA HOTEl \nMay I assist you today?')

isLogin = False

def resgister():
    print('Lets start make your account')
    firstNama = input('May I get your first name? \n>> ')
    lastNama = input('Also your last_name please \n>> ')
    fullNama = firstNama + ' ' + lastNama
    akun = input('Please put your email address \n>> ')
    password = input('Add your password \n>> ')
    people[fullNama] = {
            'fisrt name' : firstNama,
            'last name' : lastNama,
            'email' : akun,
            'password' : password
            }
    print(f'Congratulation! Welcome to our Hotel, {fullNama}! \nYour account has been successfully registered!')
    isLogin = True

def login():
    print('Hello! Welcome back')
    firstNama = input('Please put your first name \n>> ')
    lastNama = input('Please put your last name \n>> ')
    fullNama = firstNama + ' ' + lastNama
    isJalan = True
    while isJalan:
        isHitung = 0
        for chanceAcc in range(1, 4):
            akun = input('What is your account \n>> ')
            if akun == people[fullNama]['email']:
                isJalan = False
                break
            else:
                print('Sorry, we did not found your account. Please try again')
                isHitung += 1
                if isHitung == 3:
                    print('Please check your account from spelling and typing and try again later')
                    isJalan = False
                else:
                    continue

    isHitung = 0
    for chance in range(1, 4):
        password = input('Please put your account password \n>> ')
        if password == people[fullNama]['password']:
            print(f'Great! Welcome back {fullNama}')
            isLogin = True
            break
        else:
            print('Please try again')
            isHitung += 1
            if isHitung == 3:
                print('Sorry, your password is incorrect. Please try again later')
                break
            else:
                continue

'''
=========================================================
"fungsi room 1-10 di skip dulu"
=========================================================
'''

while True:
    try:
       inputHelp = int(input('1. Register \n2. Login \n3. Take a look our rooms \n>> '))
       if inputHelp == 1:
          resgister()
       elif inputHelp == 2:
           login()
       elif inputHelp == 3:
          pass
          # functionnya belum dibuat
    except ValueError:
        print('I do not know what is that meant. Please try again!')
    except KeyboardInterrupt:
        print('Do not interupt the program')


