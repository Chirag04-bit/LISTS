l1 = [1,2,3,4,5]
l2 = [6,7,8,9,10]
length = min(len(l1),len(l2))
for i in range (length):
  e1 = l1[i]
  e2 = l2[i]
  print(f"element in l1:",e1 ," element in l2:", e2)
