l=[10,20,30,40,50,60,70,80,90]
print(l)
nl=l[0:5:1]
print(nl)
n1=l[4:7:1]
print(n1)
n2=l[0:5:]#defalut-step=1
print(n2)
n3=l[:5:1]#defalut-start=0
print(n3)
n4=l[::]#default-stop=len(sequence)
print(n4)
n5=l[1:9:2]
print(n5)
n6=l[6:3:-1]#slicing using positive index
print(n6)
n7=l[-2:-5:-1]#slicing using negative index
print(n7)
n8=l[6:1:-2]
print(n8)
n9=l[::-1]#reversing the list
print(n9)
n10=l[8:-len(l)-1:-1]
print(n10)



rn="1DS22ME445"#slicing string
nrn=rn[5:7:1]
print(nrn)

tu=(1,2,3,4,5,6)#slicing tuple
ntu=tu[2:6:1]
print(ntu)

