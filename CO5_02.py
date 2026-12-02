
lines=[]
with open("sample.txt","r")as f1,open("oddline.text","w")as f2:
  count=1 
  for line in f1:
       if count%2!=0:
            f2.write(line)
       count+=1   
print("odd line copied!")