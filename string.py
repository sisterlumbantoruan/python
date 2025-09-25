#escape character
print("\"Selamat datang di projek python\"")

#string methods
text="sister"
print(text.upper())
print(text.lower())
print(len(text))
print(text.split(' '))
print(text.capitalize())
print(text.index('t'))

#slicing string
kata="Belajar Python"
print(kata[0])
print(kata[:5])
print(kata[2:7])

#String Concatenations
x="belajar"
y="python"

print(x +y)
print(x +" " + y)
print(x + " "+ str(100))

#String Format
nama="Cecep"
umur=20
maka="{} berumur {} tahun."
print(maka.format(nama, umur))

#in vs. Not in
teks="Belajar coding"
print("Belajar" in teks) 
print("koding" in teks)