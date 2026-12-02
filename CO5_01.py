


lines=[]

with open("sample.txt","r") as file:
    for line in file:
        lines.append(line.strip())
print(lines)        