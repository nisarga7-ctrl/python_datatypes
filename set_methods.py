s=set()
#ref_var.add(object)
s.add(200)
print(s)
s.add(10)
print(s)
s.add(20)#adds the object randomly into set
s.add(30)
#print(s.add(40))
#None
s2={11,22,33}
s.update(s2)#adds all the elements of collection into set
print(s)
print(s.pop())
print(s)

#s3=set()
#s3.pop()#KeyError: 'pop from an empty set'


s.remove(200)
print(s)
s.discard(22)
print(s)
s2.clear()
print(s2)

s3={1,2}
s4={4,5}
print(s3.issubset(s4))
print(s4.issuperset(s3))
print(s4.isdisjoint(s3))

s5={10,20,30,50}
s6={10,20,30,40}
print(s5.union(s6))#returns all unique elementin both sets
print(s5.intersection(s6))#returns common elements of both sets
print(s5.difference(s6))#returns elements present in s5 but not in s6
print(s5.symmetric_difference(s6))#contains uncommon elements of both sets
