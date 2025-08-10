min=[]
string = '1h 45m,360s,25m,30m 120s,2h 60s'
remv_space =string.replace(' ',',')
str_lst = remv_space.split(',')

for i in str_lst:
    if 'h' in i:
        min.append((int(i.replace('h','')))*60)
    elif 's' in i:
        min.append((int(i.replace('s','')))/60)
    elif 'm' in i:
        min.append(int(i.replace('m','')))

print('В сторке', int(sum(min)), 'минут')