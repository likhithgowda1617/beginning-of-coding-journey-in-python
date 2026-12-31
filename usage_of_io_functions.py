with open("myfolder/file3.txt","w") as f:
    f.write("hi everyone\nwe are learning file i/o\nusing Java.\nI like programming in Java")

with open("myfolder/file3.txt","r") as f:
    data=f.read()
new_data=data.replace("Java","Python")
print(new_data)

with open("myfolder/file3.txt","w") as f:
    f.write(new_data)
word="learning"
with open("myfolder/file3.txt","r") as f:
    data=f.read()
    if(data.find(word)!=-1):
        print("found")
    else:
        print("not found")


