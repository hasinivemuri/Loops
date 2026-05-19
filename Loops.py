#LOOPS
#FOR,WHILE,RANGE,BREAK,CONTINUE,PASS


#FOR LOOP!

'''a=[10,20,30,40,50]
for i in a :
    print(i)'''


'''a=[10,20,30,40,50]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a=(1,2,3,4,5)
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a={"year":2026,"month":"may", "date":16}
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a={"year":2026,"month":"may", "date":16}
for i in a:
    print(i)
    print(type(a))
    print(type(i))
for i in a.values():
    print(i)
    print(type(a))
    print(type(i))
for i in a.items():
    print(i)
    print(type(a))
    print(type(i))'''

'''a={"year":2026,"month":"may", "date":16}
for i in a.items():
    print(i)'''


'''a=[4.4,5.6]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a=[9+4j,3+5j]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''


'''a=["hello","world"]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a=[True,False]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''


#18-05-2026

#WHILE LOOP

'''a=10
while a<2:
    print(a)'''

'''a=10
while a>1:
    print(a)'''

'''a=10
while a>1:
    print(a)
    a=a-1'''

'''a=10
while a>1:
    a=a-1
    print(a)'''

'''a=10
while a>1:
    a=a-1
print(a)'''

'''a=20
while a>5:
    print(a)
    a+=3'''

'''a=20
while a<30 :
    print(a)
    a+=1'''

#RANGE LOOP
#Start-Stop-Step

#start
'''for i in range(15):
    print(i)'''

'''for i in range(16):
    print(i)'''

#stop
'''for i in range(5,20):
    print(i)'''

#start-stop-step

'''for i in range (0,30,3):
    print(i)'''

'''for i in range (2,20,2):
    print(i)'''
    
'''for i in range (5,50,5):
    print(i)'''
    

#19-05-2026

#BREAK LOOP

'''a=10
while a>1 :
    print(a)
    a=a-1
    if a==5:
        break '''


'''a=10
while a>1:
    a=a-1
    if a==5:
        break
    print(a)'''


'''for i in range(21):
    if i==14:
        break
    print(i)'''

'''a="python"
for i in a:
    if i=="h":
        break
    print(i)'''



#CONTINUE LOOP

'''a=20
while a>5:
    print(a)
    a=a-1
    if a==10:
        continue'''


'''a=20
while a>5:
    a=a-1
    if a==10:
        continue
    print(a)'''


'''for i in range(15):
    if i==10:
        continue
    print(i)'''

'''a="python"
for i in a :
    if i=="h":
        continue
    print(i)'''


#PASS LOOP

'''a=25
while a>1:
    print(a)
    a=a-1
    if a==15:
        pass'''

'''for i in range(15):
    if i==10:
        pass
    print(i)'''



