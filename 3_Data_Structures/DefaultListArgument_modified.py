

def main():
    list1 = add(1)
    print('list1 content is',list1)

    list2 = add(2)
    print('list2 content is',list2)

    list3 = add(x = 3, lst = [11, 12, 13, 14])
    print('list3 content is',list3)

    list4 = add(4)
    print('list4 content is',list4)




def add(x, lst = []): 
    if x not in lst:
        lst.append(x)
        
    return lst

main()


