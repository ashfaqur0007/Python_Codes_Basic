#duplicate number
number=[10,1,2,2,3,4,5,5,5,6,7,8,9,8]
uniques_list=[]
for item in number:
    if item not in uniques_list:
        uniques_list.append(item)
        uniques_list.sort()
print(uniques_list)