def pass_gen(length):
    import random
    karakterek = "!#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_abcdefghijklmnopqrstuvwxyz{|}~`"
    your_password = ""

    for _ in range(length):
        your_password += random.choice(karakterek)

    return your_password 

print(pass_gen(12)) 
