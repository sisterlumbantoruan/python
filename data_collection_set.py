nomor1={1,3,5,4,10}
nomor2={3,4,10,7,1,8}

nomor_union=nomor1.union(nomor2)
print(nomor_union)
#difference1=nomor1.difference(nomor2)
#print(difference1)
sym_difference = nomor1.symmetric_difference(nomor2)
print(sym_difference)
intersect=nomor1.intersection(nomor2)
print(intersect)