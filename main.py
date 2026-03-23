import random

print("== selamat datang di game tebak angka ===")
angka_random= random.randint(1,10)
kesempatan=3
while kesempatan > 0:
    tebak_angka_random=int(input("tebak angka (1-10):"))

    if tebak_angka_random == angka_random:
        print("tebakanmu benar")
        break
    elif tebak_angka_random > angka_random :
        print("terlalu besar")
    else:
        print("terlalu kecil")

    kesempatan-= 1
    print(f"sisa kesempatan:{kesempatan}")

    if kesempatan ==0:
        print(f'sayang sekali angka yang benar adalah {angka_random}')
