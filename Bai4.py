#ax+b=0
a=float(input("Nhập vào giá trị a:"))
b=float(input("Nhập vào giá trị b:"))
if a==0:
    if b==0:
        print("Phương trình vô số nghiệm")
    else:
        print("Phương trình vô  nghiệm")
else:
    x=-b/a
    print(f"x={x}")
