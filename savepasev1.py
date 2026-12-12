import os
from cryptography.fernet import Fernet as fr
running = os.path.exists("key.key") and os.path.exists("txt.txt")
if running == True:
    run = True
    while run :
        with open("key.key","rb") as k:
                     key = k.read()
                     chois = fr(key)
        print("==================")
        print("save pas v1.0")
        print("==================")
        print()
        print()
        print("1 - add pass")
        print("2 - show all pas")
        print("3 - exit  ")
        enter = int(input("your enter"))
        if enter == 1 :
                    textnew = input("your password")
                    enc = chois.encrypt(textnew.encode())
                    with open("txt.txt","ab") as t:
                        t.write(enc + b"\n")
        elif enter == 2 :
            with open("txt.txt","rb") as t:
                  for i in t:
                        sos = chois.decrypt(i)
                        print(sos.decode())
        elif enter == 3 :
            run = False




elif running == False:
    run = True
    key = fr.generate_key()
    while run :
         print("==================")
         print("save pas v1.0")
         print("==================")
         print()
         print()
         print("1 - crat key and pas")
         enter = int(input("your enter"))
         if enter == 1 :
                text = input("your password")
                chois = fr(key)
                enc = chois.encrypt(text.encode())
                with open("key.key","wb") as k:
                    k.write(key )
                with open("txt.txt","wb") as t:
                    t.write(enc + b"\n")
                run = False
                print("ty for cteait key")