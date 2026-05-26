from random import randint
import sys
import bohater
import turtle
import random
okno=turtle.Screen()
okno.setup(width=800,height=600)
okno.listen
podróżnik=turtle.Turtle()
podróżnik.shape("turtle")
podróżnik.color("pink")
podróżnik.penup()
turtle.colormode(255)
podróżnik.speed(0)
podróżnik.penup()

imie=input("Podaj imie bohatera: ")
counter=0
def sprawdzenieliczby(string):
    while True:
        try:
            return(int(input(string)))
        except:
            print("wpisz liczbe")
while True:
    katstartowy = sprawdzenieliczby("Podaj kąt startowy bohatera: ")
    if katstartowy >359 or katstartowy <0:
        print("Podaj liczbę stopni od 0 do 359")
    else:
        break
while True:
    startzapaskroków = sprawdzenieliczby("Podaj zapas kroków glównego bohatera: ")
    if startzapaskroków<=0:
        print("Wpisz liczbę dodatnią!!! ")
    else:
        break
while True:
    startżycia = sprawdzenieliczby("Podaj zapas życia glównego bohatera: ")
    if startżycia<=0:
        print("Wpisz liczbę dodatnią!!! ")
    else:
        break
x1=sprawdzenieliczby("podaj koordynate  x górnego lewego wierzchołka planety:  ")
y1 = sprawdzenieliczby("podaj koordynate  y górnego lewego wierzchołka planety planety:  ")
bok1=sprawdzenieliczby("podaj szerokość  prostokątnej planety: ")
bok2 = sprawdzenieliczby("podaj długość  prostokątnej planety: ")
x2=x1+bok1
y2=y1
x3=x2
y3=y2-bok2
x4=x1
y4=y3
while True:
    startkoordynatax=sprawdzenieliczby("Podaj koordynatą początkowo x:")
    if startkoordynatax >= x1  or startkoordynatax <= x2 :
        break
    else:
        print("Wylecialesz za planete")

while True:
    startkoordynatay=sprawdzenieliczby("Podaj koordynatą początkowo y:")
    if startkoordynatay >= y4  and startkoordynatay <= y1 :
        break
    else:
        print("Wylecialesz za planete")

podróżnik.goto(x1,y1)
podróżnik.pendown()
for i in range(2):
    podróżnik.forward(bok1)
    podróżnik.right(90)
    podróżnik.forward(bok2)
    podróżnik.right(90)
podróżnik.penup()
podróżnik.goto(startkoordynatax,startkoordynatay)
podróżnik.setheading(katstartowy)
podróżnik.pendown()
rozmiarświata=f"{bok1} X {bok2}"
pozycjax=startkoordynatax
pozycjay=startkoordynatay
pozycjastartowa=(startkoordynatax,startkoordynatay)
glównybohater=bohater.bohater(imie,pozycjastartowa,katstartowy,startżycia,rozmiarświata,startzapaskroków)

koordynatabariery1=(startkoordynatax-1,startkoordynatay+1)
koordynatabariery2 = (random.randint(x1,x2),random.randint(y3,y1))
koordynatabariery3 = (random.randint(x1,x2),random.randint(y3,y1))
koordynatażródlazdrowia=(random.randint(x1,x2),random.randint(y3,y1))
koordynataportalu=(startkoordynatax+1,startkoordynatay-1)
podróżnik.penup()
podróżnik.goto(koordynatabariery1[0],koordynatabariery1[1])
podróżnik.dot(10,"red")
podróżnik.penup()
podróżnik.goto(koordynatabariery2[0], koordynatabariery2[1])
podróżnik.dot(10, "red")
podróżnik.penup()
podróżnik.goto(koordynatabariery3[0], koordynatabariery3[1])
podróżnik.dot(10, "red")
podróżnik.penup()
podróżnik.goto(koordynatażródlazdrowia[0], koordynatażródlazdrowia[1])
podróżnik.dot(10, "green")
podróżnik.penup()
podróżnik.goto(koordynataportalu[0], koordynataportalu[1])
podróżnik.dot(20, "blue")
podróżnik.penup()
podróżnik.goto(startkoordynatax, startkoordynatay)
podróżnik.setheading(katstartowy)
podróżnik.pendown()
okno.listen()
counter2=0
def mistycznawyprawa(counter2,counter,koordynabariery1,koordynatabariery2,koordynatabariery3,koordynatażródlazdrowia,koordynataportalu):


    while True:
        if glównybohater.pozycja[0]<x1 or glównybohater.pozycja[1]<y4 or glównybohater.pozycja[0]>x2 or glównybohater.pozycja[1]>y1:
            print("Wylecialesz za planete")
            return False
            break
        else:
            break
    if glównybohater.zapaskroków!=0 and glównybohater.życia!=0:
        print("Na ciebia czeka mistycznawyprawa,w której musisz wyjść z magicznego świata,nie tracąc wszystkie życia za pomocą maksymalnie 10 kroków")
        while glównybohater.życia>0:
            if glównybohater.zapaskroków <=0:
                print("Zapas kroków zakończył się,koniec gry.Gra przegrana")
                glównybohater.pokaz()
                sys.exit()
            if glównybohater.życia>0:
                while True:
                    try:
                        a = int(input("Podaj liczbe na która chcesz posunąć koordynatax: "))

                        break
                    except ValueError:
                        print("Źle przesuwanie,wpisz popraawne dane")
                while True:
                    try:
                        b = int(input("Podaj liczbe na która chcesz posunąć koordynatay: "))


                        break
                    except ValueError:
                        print("Źle przesuwanie,wpisz popraawne dane")

                glównybohater.pozycja=(glównybohater.pozycja[0]+a,glównybohater.pozycja[1]+b)
                podróżnik.goto(glównybohater.pozycja[0],glównybohater.pozycja[1])
                if glównybohater.zapaskroków==0:
                    print("Stracilesz wszystkie kroki,misia nie udana")
                else:
                    glównybohater.zapaskroków=glównybohater.zapaskroków-1
                    glównybohater.liczbakroków=glównybohater.liczbakroków+1
            else:
                print("Stracilesz wszystkie życia.Konieć gry.Gra przegrana")
                sys.exit()
            if koordynatabariery1==glównybohater.pozycja or koordynatabariery2==glównybohater.pozycja or koordynatabariery3==glównybohater.pozycja:
                print("Trafilesz na magiczną półapke,która zabrała u ciebia jedno życie. ")
                glównybohater.życia=glównybohater.życia-1
            if koordynatażródlazdrowia==glównybohater.pozycja:
                print ("Znalazłesz tajemne żródło odrodcze,które odnowiło cie jedno życie.")
                glównybohater.życia=glównybohater.życia+1
            if koordynataportalu==glównybohater.pozycja:
                print("znalazlesz tajemny portal i uciknelesz z magicznej planety")
                print("Koniec wyprawy.Gra wygrana")
                glównybohater.pokaz()
                counter2=counter2+1
                sys.exit()
            glównybohater.pokaz()
    else:
        print("koniec wyprawy")
        counter=counter+1

while not imie=="":
   if counter2>0:
       turtle.done()
       break
   #if  mistycznawyprawa(counter2,counter,koordynatabariery1,koordynatabariery2,koordynatabariery3,koordynatażródlazdrowia,koordynataportalu):
       break
   if glównybohater.życia==0 or glównybohater.zapaskroków==0 :
       print("Ups,niezmogłesz wyjśc żywym z tej misii.Gra przegrana")
       glównybohater.pokaz()
       counter=counter+1
       turtle.done()
       sys.exit()
   else:
       if counter==0 :
            mistycznawyprawa(counter2,counter,koordynatabariery1,koordynatabariery2,koordynatabariery3,koordynatażródlazdrowia,koordynataportalu)
       else:
           turtle.done()
           break
