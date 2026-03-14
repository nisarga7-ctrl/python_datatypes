s="python is a programming language"
print(s)
print(id(s))# returns the id(address) of string s


#.title()--it returns the new string which contains first character of each word is Titlecased
ts=s.title()
print(ts,id(ts))#s and ts both are stored in different address

#.capitalize()
cp=s.capitalize()#only first string's  first character will be uppercase(capitalized)
print(cp)

#.upper()
up=s.upper()# returns the new string where all the characters  in string will be uppercased
print(up)

#.isupper()
bv=s.isupper()#returns the bool value --if yes returns true else false
print(bv)

bv1=up.isupper()
print(bv1)

#.lower()
ls=up.lower()#returns new string having lowercase form characters
print(ls)
#.islower()  returns true if the string is in lower case
il=ls.islower()
print(il)
nl=up.islower()
print(nl)

#.startswith("substring")
sw=s.startswith("pyth")#return true if the string starts with mentioned substring
print(sw)
nw=s.startswith("Py")#case sensitive
print(nw)

#.endswith()
ew=s.endswith("guage")#return true if the string ends with the specified suffix else false
print(ew)
nw1=s.endswith("program")
print(nw1)

#.index("substring")
ix=s.index('p') # returns the index of first occuring substring
print(ix)
ax=s.index("l")
print(ax)

#.count("substring")
size=s.count("a")# returns number of times a substring present
print(size)

#.replace("substring","new substring")
rp=s.replace("a","zyx")#returns a new string wherein the original substring is replaced by new string
print(rp)

#swapcase()
sc=s.swapcase()#returns a new string where the case is swapped
print(sc)

#.isalpha()
al=s.isalpha()#returns True if the string contains only alphabets
print(al)
n="Pythonisaplant"
ns=n.isalpha()
print(ns)

#.isdigit()
dig=s.isdigit()#returns True if the string contains only numbers
print(dig)
num="12344978687"
nd=num.isdigit()
print(nd)

#.isalnum()
an=s.isalnum()#returns True if the string containsonly alphabets or combination of alphabets and digits  or only digits
print(an)

aln="yt45666666666666677gtt"
nn=aln.isalnum()
print(nn)

#.lstrip()
str3="      python        "#it returns the newstring removes leading whitespace
s4=str3.lstrip()
print(str3)
print(s4,)

#.rstrip(0

print(str3)
s5=str3.rstrip()#returns the newstring by removing the trailing whitespace
print(s5,len(str3))

#.strip()
s6=str3.strip()#return  a copy of the string with leading and trailing white space removed
print(s6,len(s6))

s7=s.replace(" ","")#removes the between whitespace
print(s7)

#.split()
s8=s.split()#return a list of the substring in the string ,using sep as the seperator string
print(s8)

print(len(s.split()))

state="where-there-is-a-will"
s9=state.split(sep='-')
print(s9)

#"string".join(1 iterableof string)
s1=['a','b','c','d']

newstate='-->'.join(s1)#it returns the string after applying the given string after every item/ele present in iterable/collection
    
print(newstate)

