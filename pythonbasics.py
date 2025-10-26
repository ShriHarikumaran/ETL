#list1= [1, 2, 3, 4, 5, 1, 2, 5, 5]

def countofoccurence(lst):
    dct={}
    for i in lst:
        if i in dct:
            dct[i]=dct[i]+1

