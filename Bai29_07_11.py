# hàm tính tổng của a và b
def Tongab(a,b):
    return (a+b)

# Định nghĩa 1 hàm kg có kiểu trả về
def Tongab1(a,b):
    print(f"{a}+{b}={a+b}")

def SN(n):
    s=0
    for i in range(1,n+1):
        s=s+i
    return s
# Tính n!
def GT(n):
    p=1
    if n==0 or n==1:
        return 1
    for i in range(2,n+1):
        p=p*i
    return p

def CKN(k,n):
    return GT(n)/(GT(k)*GT(n-k))
def SN1(n):
    s=0
    for i in range(1,n+1):
        s=s+SN(i)/GT(i)
    return s
#list
# TOng từ các phần tư cua list
def TongA(a):
    s=0
    for i in range(0,len(a)):
        s=s+a[i]
    return s
#
# TOng từ các phần tư cua list
def TongAC2(a):
    s=0
    for x in a:
        s=s+x
    return s
# # Gọi hàm
# a=10
# b=20
# s=Tongab(a,b)
# print(f"{a}+{b}={s}")
# # Gọi thu tuc
# Tongab1(a,b)