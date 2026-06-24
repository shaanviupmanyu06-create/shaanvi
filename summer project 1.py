import mysql.connector as ms
con=ms.connect(host='localhost',user='root',password='',database='bank')
cursor=con.cursor()
#interest program of bank
print('---MENU---')
print('1.Show data in bank')
print('2.Enter data in bank')
print('3.Delete data from bank')
print('4.Find interest of amount')
print('5.Exit')
ch=int(input('Enter your choice:'))
if ch==1:
    cursor.execute('select*from bank')
    data=cursor.fetchall()
    count=cursor.rowcount
    for row in data:
        print(row)
elif ch==2:
    sno=int(input('enter sno:'))
    name=input('enter name:')
    amount=int(input('enter amount:'))
    query="insert into bank values('{}','{}','{}')".format(sno,name,amount)
    cursor.execute(query)
    con.commit()
    print('data entered successfully')
    con.close()
elif ch==3:
    n=int(input('enter the sno from bank:'))
    query=f"delete from bank where sno={n}"
    cursor.execute(query)
    con.commit()
    print('data deleted successfully')
    con.close()
elif ch==4:
    n=int(input('enter the sno:'))
    a=int(input('enter the time:'))
    i=int(input('enter invest:'))
    t=(a)*365
    query=f"select amount from bank where sno={n}"
    cursor.execute(query)
    result=cursor.fetchone()
    amount=result[0]
    print(f"amount found:{amount}")
    interest=(i*t*amount)/100
    print(f"calulated interest:{interest}")
elif ch==5:
    print('program ends')
else:
    print('you entered wrong choice')
