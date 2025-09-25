import math as m

#1.Foydalanuvchidan butun son olib, uning kvadratini va kubini hisoblovchi dastur yozing.
son1=int(input("kiriting: "))
print(m.pow(son1,2))
print(m.pow(son1,3))


#2.Foydalanuvchidan ikkita son olib, birinchisini ikkinchining darajasiga oshiruvchi dastur yozing.
rq1=int(input("son kiriting 2: "))
rq2=int(input("sonning darajasini kiritin: "))
print(m.pow(rq1,rq2))


#3.Matematik konstantalar (math.pi, math.e) dan foydalangan holda hisob-kitob bajaruvchi dastur yozing.
print(m.pi**2)
print(m.e**3)

#4.Foydalanuvchidan ixtiyoriy son olib, uni yaxlitlaydigan dastur yozing (math.ceil(), math.floor() yordamida).
ber=float(input("kasrli son kriting: "))
print(m.ceil(ber))
print(m.floor(ber))


#5.Kvadratning tomon uzunligini foydalanuvchidan olib, uning yuzasi va perimetrini hisoblab chiqaruvchi dastur yozing.
s=float(input("kvd uzunligini kiriting"))
print(f"yuzasi;   {s**2}")
print(f"perimetiri,{4*s}")