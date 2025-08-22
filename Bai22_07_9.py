a=[12,3,5,8,9]
# Tinh tổng các phần tử của list
# dùng vòng for
s=0
for i in range(len(a)):
    s=s+a[i]
print(s)
# Tinh tổng các phần tử của list có vi trí lẽ
s=0
for i in range(len(a)):
    if i%2==1:
        s=s+a[i]
print(f"Tong cac phan tu vi tri le:{s}")