f = open("text.txt","r",encoding="UTF-8")
a = f.read()
print(a)
b = f.readline()
print(b)
c = f.readlines()
print(c)
f.close()

f = open("text.txt","w",encoding="UTF-8")
f.write("descend")
print(f)
d = ["inscend","base"]
f.writelines(d)s
print(f)
f.close()

f = open("text.txt","w",encoding="UTF-8")
f.write("descend")
print(f)
f.close()
