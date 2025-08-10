def digit_root(num):
    a=[]
    for i in str(num):               
        a.append(int(i))
        if sum(a)> 9:
            num=sum(a)
        elif sum(a) <= 9:
            print('Вот -', sum(a))
        else:
            digit_root(str(num))
        

            # print('Вот -', num)

    #     print(num)
    
    # print(a)

digit_root(4851)
