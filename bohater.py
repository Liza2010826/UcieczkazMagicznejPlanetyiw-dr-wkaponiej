class bohater:
     def __init__(self,imie,pozycjastartowa,katstartowy,startżycia,rozmiarświata,startzapaskroków):
         self.imie = imie
         self.pozycjastartowa = pozycjastartowa
         self.katstartowy= katstartowy
         self.pozycja = pozycjastartowa
         self.rozmiarświata = rozmiarświata
         self.liczbakroków=1
         self.startzapaskroków=startzapaskroków
         self.zapaskroków=startzapaskroków
         self.startżycia=startżycia
         self.życia=startżycia
     def pokaz(self):
         print(self.imie)
         print("Pozycja startowa: ",self.pozycjastartowa)
         print("Kąt startowy bohatera: ",self.katstartowy)
         print("Pozycja: ",self.pozycja)
         print("Numer kroku: ",self.liczbakroków)
         print("Pozostaly zapas kroków: ",self.zapaskroków,"/",self.startzapaskroków)
         print("Pozostale życja/początkowe życja: ",self.życia,"/",self.startżycia)
         print("Rozmiar świata: ",self.rozmiarświata)
