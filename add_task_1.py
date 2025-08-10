types = {
    1: 'Блокирующий',
    2: 'Критический',
    3: 'Значительный',
    4: 'Незначительный',
    5: 'Тривиальный'
}


tickets = {
    1: ['API_45', 'API_76', 'E2E_4'],
    2: ['UI_19', 'API_65', 'API_76', 'E2E_45'],
    3: ['E2E_45', 'API_45', 'E2E_2'],
    4: ['E2E_9', 'API_76'],
    5: ['E2E_2', 'API_61']
}


tic =[]
ticket_no_doubl={}
type_ticket={}

def del_doubles():
    for key, value in tickets.items():
        for i in value:
            if i not in tic:
                tic.append(i)
     
    for key,value in tickets.items():
        tic_min = tic
        vl=[]
        for i in value:
            if i in tic:
                vl.append(i)
                tic_min.remove(i)
                ticket_no_doubl[key]=vl
    
    for key, value in types.items():
        if types.keys() == ticket_no_doubl.keys():
            type_ticket[value]= ticket_no_doubl[key]
    
    print(type_ticket)

del_doubles()

