#Rotate the list one position to the right. list=1 2 3 4 5
o_list =[1,2,3,4,5]
last = o_list[len(o_list)-1]
new_list = []
new_list.append(last)
for i in range(0,4):
    new_list.append(o_list[i])
print(new_list)    