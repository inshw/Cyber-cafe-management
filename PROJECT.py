import mysql.connector
mycon=mysql.connector.connect(host='localhost',user='root',passwd='insha',database='cybercafemanagement')

if mycon.is_connected():
    print('......Successfully Connected !......')

def login():
    un=input('Enter User_Name:')
    p=input('Enter Password:')
    if un=='insha' and p=='falah':
        print('\n','✨','\t','\t','\t','\t','       ','✨','\n','     ',
              '☕...WELCOME TO OUR CAFE...☕','    ','\n','✨',
              '\t','\t','\t','\t','       ','✨','\n')
    else:
        print('\n','((o⊙﹏⊙o))...INFORMATION INCORRECT...((o⊙﹏⊙o))','\n')
        login()
login()
#1#########################################################################################################################

def menu():
    
    cursor= mycon.cursor()
    
# execute your query
    cursor.execute("SELECT * FROM menu")
  
# fetch all the matching rows 
    result = cursor.fetchall()
    
# loop through the rows
    for row in result:
        print(row,'\n')
    opt()
    
#2###############################################################################################################################
def TryOutTodaysSpecial():
    
    cursor= mycon.cursor()
    cursor.execute("SELECT * FROM tryOuttodaysspecial")
    result = cursor.fetchall()
    for row in result:
        print(row,'\n')
    opt()
    
    
#3###############################################################################################################################
def cafedetails():
    
    cursor= mycon.cursor()
    cursor.execute("SELECT * FROM cafedetails")
    result = cursor.fetchall()
    for row in result:
        print(row,'\n')
    opt()
#4################################################################################################################################
def use1():
    name=input('Enter Name:')
    time=int(input('Enter Time Period Of Usage (In mins):'))
    price=time*(0.6)
    data=[name,time,price]
    cursor= mycon.cursor()
    sql='INSERT INTO internet(Name,Time,Price) values(%s,%s,%s)'
    cursor.execute(sql,data)
    mycon.commit()

    
    data=[name]
    cursor= mycon.cursor()
    print('\t','Amount to be paid:','$',price,'\t')
    sql="SELECT price FROM internet where name=%s "
    cursor.execute(sql,data)
    opt()
    
########################    
def use2():
    cursor= mycon.cursor()
    cursor.execute("SELECT * FROM internet")
    result = cursor.fetchall()
    for row in result:
        print(row,'\n')
    opt()
#5################################################################################################################################
def r():
    Name=str(input('ENTER YOUR NAME:'))
    Comments=input('ENTER YOUR REVIEW:')
    Stars=int(input('ENTER RATINGS (1-7):'))
    
    for range in (1,Stars):
        ii=('⭐')*(Stars)

    
    data=[Name,Comments,ii]
    cursor= mycon.cursor()
    sql='INSERT INTO Reviews (Name,Comments,Stars) values(%s,%s,%s)'
    cursor.execute(sql,data)
    mycon.commit()
    
    cursor= mycon.cursor()
    sql="SELECT * FROM Reviews"
    cursor.execute(sql,)
    result = cursor.fetchall()
    for row in result:
        print(row,'\n')    
    opt()
#6################################################################################################################################
def m():
    cursor= mycon.cursor()
    cursor.execute("SELECT * FROM MusicPlayList")
    result = cursor.fetchall()
    for row in result:
        print(row,'\n')
    opt()
#7#################################################################################################################################
def staff():
    cursor= mycon.cursor()
    cursor.execute("SELECT * FROM staff")
    result = cursor.fetchall()
    for row in result:
        print(row,'\n')
    
    cursor= mycon.cursor()
    cursor.execute("SELECT * FROM staff")
    result = cursor.fetchall()
    for row in result:
        print(row,'\n')
    opt()

########################################################################################
def cusa():
    e=int(input('Enter No:'))
    if e==1:
        menu()
    elif e==2:
        TryOutTodaysSpecial()
    elif e==3:
        cafedetails()
    elif e==4:
        use1()
    elif e==5:
        r()
    elif e==6:
        staff()
    elif e==7:
        m()
    elif e==8:
        use2()
    elif e==9:
        amd()
    else:
        print("...INVALID NO ENTERED !...")

def cusc():
    e=int(input('Enter No:'))
    if e==1:
        menu()
    elif e==2:
        TryOutTodaysSpecial()
    elif e==3:
        cafedetails()
    elif e==4:
        use1()
    elif e==5:
        r()
    else:
        print("...INVALID NO ENTERED !...")
######################################################################################################################################
def ta():
    print('PICK YOUR CHOICE (~●◡●)~ ')
    print('\n',
              '1) MENU','\n',
              '2) TRY OUT TODAYS SPECIAL','\n',
              '3) CAFE DETAILS','\n',
              '4) USE INTERNET','\n',
              '5) REVIEWS','\n',
              '6) STAFF DETAILS','\n',
              '7) MUSIC PLAY LIST','\n',
              '8) CUSTOMER DETAILS','\n',
              '9) ALTER')
    cusa()
##############################################################
def tc():
    print('PICK YOUR CHOICE (~●◡●)~ ')
    print('\n',
          '1) MENU','\n',
          '2) TRY OUT TODAYS SPECIAL','\n',
          '3) CAFE DETAILS','\n',
          '4) USE INTERNET','\n',
          '5) REVIEWS')
    cusc()
################################################################
def p():
    aaa=input('Enter User_Name:')
    bbb=input('Enter Password:')
    if aaa=='cyber' and bbb=='cafe':
        print('\n','✨...Welcome...✨','\n')
        ta()

    else:
        print('\n',' INTRUDER_ALERT! ╚(•⌂•)╝','\n')
        print('\n',' TRY AGAIN ','\n')
        info()
####################################################################
def info():
    
    ca=str(input('If you are a Customer Type c , if Admin then type a :'))

    if ca=='c'or ca=='C':
        tc()
    elif ca=='a'or ca=='A':
        p()
    else :
        print('\n','PLEASE ENTER CORRECT INFORMATION !','\n')
        info()
####################################################################

def amd():
    print('WOULD YOU LIKE TO :','\n',
          '1) ADD DATA','\n',
          '2) MODIFY DATA','\n',
          '3) DELETE DATA')
    print('\n',
              '1) MENU','\n',
              '2) TRY OUT TODAYS SPECIAL','\n',
              '3) CAFE DETAILS','\n',
              '4) USE INTERNET','\n',
              '5) REVIEWS','\n',
              '6) STAFF DETAILS','\n',
              '7) MUSIC PLAY LIST','\n',
              '8) CUSTOMER DETAILS')
    n=int(input('Enter Alteration :'))
    nn=int(input('Enter Table Name :'))
    if nn==1:
        cursor= mycon.cursor()
        cursor.execute("SELECT * FROM menu")
        result = cursor.fetchall()
        for row in result:
            print(row,'\n')
        if n==1:
          sno=int(input('ENTER SNO :'))
          menu=input('ENTER MENU ITEM :')
          price=int(input('ENTER PRICE OF ITEM :'))
          it=input('ENTER ITEM TYPE :')

          data=[sno,menu,price,it]
          cursor= mycon.cursor()
          sql='INSERT INTO Menu(Sno,Menu,Price$,Itemtype) values(%s,%s,%s,%s)'
          cursor.execute(sql,data)
          mycon.commit()
    
          cursor= mycon.cursor()
          sql="SELECT * FROM Menu"
          cursor.execute(sql,)
          result = cursor.fetchall()
          for row in result:
              print(row,'\n')
          print('CONTINUE EDITTING ?')
          c=input('TYPE YES OR NO ')
          if c==y:
              amd()
          else:
            print('\n',' (ﾉ◕ヮ◕)ﾉ*:･ﾟ✧ ','\n',
              '     Please come again','\n',
              '        Bye~Bye~')
  
        
          
          
################################################################


def opt():
    print('Would you like to continue ?')
    b=input('Enter Yes or No :')    
    if b=='y'or 'Y' or 'yes':
        ca=str(input('If you are a Customer Type c , if Admin then type a :'))
        if ca=='a':
            p()
        else:
            tc()
    elif b=='n' or 'N' or'NO'or 'no':
        print('\n',' (ﾉ◕ヮ◕)ﾉ*:･ﾟ✧ ','\n',
              '     Please come again','\n',
              '        Bye~Bye~')

info()        
