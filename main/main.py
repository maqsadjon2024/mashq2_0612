# 2-misol
sentence = input("Jumlani kiriting: ")

result = ""

for word in sentence.split():
    result += word[0]

print(result)

# 3-misol
royxat = [4, 7, 2, 5, 1, 10]
yangi_royxat = []

for i in range(len(royxat)):
    yangi_royxat.append(royxat[i] * i)

print(yangi_royxat)

# 4-misol
words = ["dasturlash", "kitob", "shunday", "kompyuter", "ilm", "maktab"]

birinchi = ""
ikkinchi = ""

for word in words:
    if len(word) > len(birinchi):
        ikkinchi = birinchi
        birinchi = word
    elif len(word) > len(ikkinchi) and word != birinchi:
        ikkinchi = word

print("1-chi eng uzun so‘z:", birinchi)
print("2-chi eng uzun so‘z:", ikkinchi)
