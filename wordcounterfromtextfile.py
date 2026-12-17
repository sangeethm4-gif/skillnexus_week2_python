file=open("sample.txt","r")

content=file.read()

words=content.split()
lines=content.splitlines()
characters=len(content)

print("Total words:",len(words))
print("Total lines:",len(lines))
print("Total characters:",characters)

file.close()