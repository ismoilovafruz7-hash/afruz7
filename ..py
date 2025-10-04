musbat1=int(input("birrinchi sonni yozing: "))
musbat2=int(input("ikkinchi sonni yozing: "))
if musbat1 > 0:
    print("musbat")
elif musbat1 < 0:
    print("manfiy")
else:
    print("error")
if musbat2 > 0:
    print("musbat")
elif musbat2 < 0:
    print("manfiy")
else:
    print("error")
yosh=int(input("yoshingizni yozing: "))
if yosh < 18:
    print("hush kelibsiz")
elif yosh > 18:
    print("siz qabul qilindingiz")
else:
    print("error")
son1 = float(input("Birinchi sonni kiriting: "))
son2 = float(input("Ikkinchi sonni kiriting: "))
if son1 > 0 and son2 > 0 and son1 > son2:
    print("Ikkala son ham musbat va birinchi son ikkinchisidan katta")
else:
    print("hato")
if (son1 > 0 and son2 > 0) or (son1 > son2):
    print("Yoki ikkala son musbat,yoki birinchi son ikkinchisidan katta")
else:
    print("error")
togri_login = "user123"
togri_parol = "parol456"
login = input("Loginni kiriting: ")
parol = input("Parolni kiriting: ")
if login == togri_login and parol == togri_parol:
    print("tizimga xush kelibsiz!")
else:
    print("xato login yoki parol")