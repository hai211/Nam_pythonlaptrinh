# bai1

import math


def dien_tich_hinh_tron(r:int):
    return math.pi * r * r


def kiem_tra_so_nguyen_to(n:int) -> bool:
    if n < 2:
        return False
    for i in range(2,(n**0.5)+1):
        if n % i == 0:
            return False
    return True


def tong_hai_so(a:int,b:int):
    return a + b
tong = tong_hai_so(1,1)
# print(tong)

# n = int(input("nhap: "))
# tich = 1

# for i in range(1,n+1):
#     tich = tich *i 
# print(tich)


def daonguoc(s:str):

    return s[::-1]

s = "hello"
ketqua = daonguoc(s)
print(ketqua)
