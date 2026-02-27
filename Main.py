"""
#1
print (list(range(45,7,-3)))

#2
List_2=[] #Создаем пустой список
j=0
while True: #Создаем цикл с невыполнимым условием
    List_2.append(j) #Добавляем  новый элемент j
    if List_2[j]>=10:
        break #Прерываем цикл
    j+=1 #Переходим к новому  элементу
print ("List_2", List_2)

#3
List_3=[1,2,3] #Создаем список
DICT={1:6,2:5,3:4} #Создаем словарь
for a in DICT: #Выполняем обход словаря
    List_3.append(DICT[a]) #Добавляем новый элемент из словаря в список
print("List_3", List_3)
List_3.sort() # Сортируем список
print("Sorted List_3", List_3)

#4
List_4_1=[1,2,3]
List_4_2=[3,4,5]
print(not set(List_4_1).isdisjoint(set(List_4_2)))

#5
Num=int(input('enter a number of rectangulars: '))
SQUARE=set()
LENGHT=[]
WIDTH=[]
i=0
while i<Num:
    LENGHT.append(int(input('enter a length of rectangular{}: '.format(i+1))))
    WIDTH.append(int(input('enter a width of rectangular{}: '.format(i+1))))
    SQUARE.add(LENGHT[i]*WIDTH[i]) #Добавляем во множество элемент со значением площади
    i+=1
print("SQUARE: ", SQUARE)
LIST_S=list(SQUARE)
LIST_S.sort()
if len(SQUARE)%2==0:
    Mediana=(LIST_S[len(SQUARE)//2]+LIST_S[len(SQUARE)//2-1])/2
else:
    Mediana=LIST_S[len(SQUARE)//2]
print("Mediana: ", Mediana)
New_Square=set(filter(lambda x:x>=Mediana, SQUARE)) #Создаем множество, где все элементы больше медианы
print("SQUARE without numbers under Mediana: ", New_Square)
print("SUM: ", sum(New_Square), "; Lenght_of_new_square: ", len(New_Square))
Result=sum(New_Square)/len(New_Square) #Делим сумму площадей на количество площадей
print("Summ of squares devided by number of squares: ", Result)
"""
''' Del_List=[]
for a in SQUARE:
    if a<Mediana:
        Del_List.append(a)
for a in Del_List:
    SQUARE.discard(a)
'''
"""
#6
def fun_6 ():
    D = {} #Создаем пустой словарь
    Num=int(input('enter a number of keys: '))
    for i in range (Num):
        Value=str(input('enter a value{}: '.format(i+1)))
        D[int(input('enter a key{}:'.format(i+1)))] = Value
    print(D) #Выводим словарь
    K=list(D.keys()) #Выводим ключи
    print (K,'; max K: ', max(K),'; min K: ', min(K))
    V=list(D.values()) #Выводим значения
    print (V,'; Value under the max K:', D[max(K)],'; Value under the min K:', D[min(K)])
    List_K_2=K #Создаем второй лист ключей для сортировки к поиску медианы
    List_K_2.sort()
    if len(K)%2==0:
        M=(List_K_2[len(K)//2]+List_K_2[len(K)//2-1])/2
    else:
        M=List_K_2[len(K)//2]
    print(M) #Выводим медиану
    New=list(filter(lambda x: x>=M, D)) #Создаем список ключей нового словаря
    New_Dict={} #Создаем пустой словарь
    print (New)
    i=0
    j=0
    while i<len(K): #Заполняем новый словарь значениями с соответствующими ключами отфильтрованного словаря
        if K[i]==New[j]:
            New_Dict[int(New[j])]=V[i]
            j+=1
        i+=1
    print(New_Dict)
fun_6()
"""
#7
def fun7 (seconds):
    days=seconds//(60*60*24) #Определяем число дней, отбрасыывая остаток от деления
    print(days,end=':')
    seconds_left=seconds%(60*60*24) #Определяем число оставшихся секунд, беря остаток от деления
    hours=seconds_left//(60*60)
    print(hours,end=':')
    seconds_left=seconds_left%(60*60)
    minutes=seconds_left//(60)
    print(minutes,end=':')
    seconds_for_output=seconds_left%(60)
    print(seconds_for_output)
fun7 (int(input('enter a seconds: ')))