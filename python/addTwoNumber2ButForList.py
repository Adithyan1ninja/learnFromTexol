def addTwoNumbers(l1, l2):
    if len(l1)>len(l2):
        j=len(l1)
        k=len(l2)
        b=l1
    else:
        j=len(l2)
        k=len(l1)
        b=l2
    #result_list=[]
    tem=0
    tem2=0
    for i in range(k):
        l1[i]=(l1[i]+l2[i])
        if l1[i]>=10:               
            tem=0
            tem=l1[i]/10
            tem2=l1[i]%10
            l1[i]=tem2
            if i+1==j==k:
                l1.append(int(tem))
            else:
                l1[i+1]=int(l1[i+1]+tem)
    return(l1)

a=[2,4,3]
b=[5,6,6]
print(addTwoNumbers(a,b))


