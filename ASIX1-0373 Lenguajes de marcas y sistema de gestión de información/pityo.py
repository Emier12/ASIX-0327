"""

dia_setmana =  int(input("Introdueix dia de la setmana: "))

if dia_setmana ==1:
    print ("dilluns")
elif dia_setmana ==2:
    print("Dimarts")
elif dia_setmana ==3:
    print("Dimecres")
elif dia_setmana ==4:
    print("Dijous")
elif dia_setmana ==5:
    print("Divendres")
elif dia_setmana ==6:
    print("Disabte")
elif dia_setmana ==7:
    print("Diumenge")

match dia_setmana:
    case 1:
        print("dilluns")
    
    case 2:
            print("Dimarts")

    case 3:
            print("Dimecres")
    case 4:
            print("Dijous")
    case 5:
            print("Divendres")
    case 6:
            print("Disabte")
    case 7:
            print("Diumenge")
    case _:
            print("No has introduit un dia valid")

numero = int(input("Introduce un numero"))

match numero:
    case n if n<0:
        print("El numero es negativo")
    case n if n==0:
            print("El  numero es cero")
    case _:
        print("El numero es positivo")

muestra por la pantalla los numeros desde el uno hasta el 5.
n=1
while n!=6:
    print(n)
    n = n+1
print(n)

demana numeros al usuario fins que introdueix un numero positiu



dia = input("Introduce un dia de la semana: ")
dia_laborables = ["dilluns","dimarts","dimecres","dijous","divendres"]

match dia:
    case dia_usuari if dia_usuari == "dissabte" of dia_usuari == "diumenge"
        print("Cap de setmana")
    case dia usuari if dia_usuari in dia_laborables:
        print("Dia laborable")
    case _:
        print("Dia no valid")
n = int(input("Introduiex un nuumero positiu: (>=0):"))

while n <=0:
    print("Error quiero un numero positivo")
    n = int (input("introduce un numero positivo: "))

numero = -1
# estic dins del bucle metnre el numero sigui negatiu
# el numero que ha puesto es menor que 0? si, vuelve a preguntar hasta que sea positivo
while numero <0:
   try:
        numero = int(input("Introduiex un nuumero positiu: (>=0):"))
   except ValueError:
       print("Has de introducir un numero")


#Pide numeros al usuario y finaliza cuando el usuario te introduzca. 5 numeros pares y hay que comprobar si se introducen caracteres.       
# pide numeros al usuario y finzalisa cuando el usuario te ponga 3 numeros pares consecutivos. hay que comprobar si se introducen caracteres.
pares_consecutivos = 0

print("Introduce numeros")

while pares_consecutivos < 3:
    entrada = input(f"Introduce un numero (Llevas {pares_consecutivos} seguidos): ")

    try:
        numero = int(entrada)
        
        if numero % 2 == 0:
            pares_consecutivos += 1 
            print(f"god {numero} es par. Llevas {pares_consecutivos} seguidos.")
        else:
            pares_consecutivos = 0   
            print(f"El {numero} es impar.")
            
    except ValueError:
        print("Error: Introduce solo números enteros.")
        pares_consecutivos = 0
print("Has introducido 3 números pares seguidos.god ")


#7.2.2.1	Teoria: Suma de números 
#Fes un programa en Python que demani números enters a l'usuari i els desi en una llista. Després de cada número, preguntarà si vol continuar introduint-ne més. Caldrà controlar que introdueixi un valor correcta (‘s’ o ‘n’), en cas contrari es torna a demanar el valor.
#Quan decideixi acabar, el programa mostrarà tots els números introduïts i la seva suma total. Utilitza una llista per a desar els números.
#Si s'introdueix una dada incorrecta, mostrarà un missatge d'error i tornarà a demanar el número.
#el promedio de los valores

OPCIONS_CORRECTES = ['S','N']
llista_numeros = []
continuar = True
while continuar:
    try:
        num = int (input("Introduce un numero: "))
        llista_numeros.append(num)

        confirmacio_usuari = input("Vols continuar?: {OPCIONS_CORRECTES}").lower()
    except ValueError:
        print("Has de introducir un numero")
        continue
        while ConnectionRefusedError not in OPCIONS_CORRECTES:
            confirmacio_usuari = input("Vols continuar?: {OPCIONS_CORRECTES}").lower()

        if confirmacio_usuari == 'n':
            continuar=False
print(llista_numeros)

try:
    num_enterto = int(input("Introduiex un numero: "))
    while 100:
        contador = input("")
except ValueError:
    print("Has introduir un numero.")

# demana dumeros fins que hagi introduit 3 numeros negatius es un bucle while y un for para saber cuantas interaciones se ha de hacer y un while no sabes scuantas veces estaras adentro

cont_negatius = 0
TOTAL_NEGATIUS = 3
cont_positius = 0
cont_invalids = 0
petit = None
gran = None
total = 0

# no tendrá un valor valido "incognita"
while cont_negatius < TOTAL_NEGATIUS:
    try:
        num = int(input("Introdueix un numero: "))
    except ValueError:
        print("Has introducido un valor invalido")
        cont_invalids = cont_invalids +1
        continue

# tengo que decirle que vaya para arriba "al bucle para volver a intentarlo"

# como actualizo en contador de negativos? "la constante te dice cunado debes de salir"
# calculo de la cantidad de numeros negativos y positivos.
    if num <0:
        cont_negatius = cont_negatius +1
    else:
        cont_positius = cont_positius +1
    #calcul del numero mas grande
    #si el valor que yo te di primero o cuando ya tienes un valor correcto y mas grande mas grande que el valor gran que ya te di,
    if gran==None or gran:
        gran = num
    #calcul del numero mas pequeño
    if petit==None or num<petit:
        petit=num

    # acomulamos el numero 
    # si total vale cero y num vale cuatro, pues total será 4
    total = num + total



print("RESUM")
print(f"Total de numeros:                {cont_positius+cont_negatius}")
print(f"Total de positius                {cont_positius}")
print(f"Total de negatius                {cont_negatius}")
print(f"Total de invalidos               {cont_invalids}")
print(f"El numero mas grande es:         {gran}")
print(f"El numero mas pequeño es:        {petit}")
print(f"La suma total es:                {total}")
print(f"El promedio de los numeros es:   {total/(cont_positius+cont_negatius):.2f}")

suma = 0
continuar = 's'

while continuar=='s' and suma<100:
    try:
        num =int(input("introdueix un numero: "))
    except ValueError:
        print("No has introducido un valor valido")
        continue

    suma = num+suma
    print(f"Portes {suma} \n")
    # como hago para que no me vuelva a preguntar si le pongo a 100? con if porque le preguntas si es menor de 100 y si lo es, pues no lo hace, y si lo hes entra en el bucle

    if suma<100:
        continuar = input("Vols continuar (s/n):  ")
        while continuar !='s' and continuar !='n':
            print("Vols continuar?: ")
print(f"la suma total dels numeros ha sigut de {suma}")

lista = ["ana","berta","carla"]

for nombre in lista:
    for caracter in nombre:
      print(caracter)
    print ()


notes = [5, 7, 3, 9,6]

notes.append(8)

notes.insert(0,10)
notes.remove(3)
notes [0] = 6
#elimina el ultimo elemeçnto de la lista
ultima = notes.pop()
print(f"ultima={ultima}llista = {notes}")

segona = notes.pop(1)
print(f"Segona={segona}ltimallista = {notes}")


# le puedes decir por donde empiesas"el uno" y terminas en el 4 
llista_temporal = notes[1:4]

# le puedes decir por donde empiesas"el uno" y terminas en el 4 y con saltos de dos "predeterminado en uno"
llista_temporal = notes[1:4:2]

llista_temporal = notes[1:3]
print(f"Llista={notes}, Llista Temporal={llista_temporal}")
llista_temporal.clear()
print(f"Llista={notes}, Llista Temporal={llista_temporal}")

notes.sort ()
print(f"Llista= {notes}")


notes.sort (reverse=True)
print(f"Llista= {notes}")

#3.3. A partir de la llista = [3,5,6,1,2,3], crea una altra llista
# amb els valors ordenats. Comprova com ha quedat cada una de les #llistes
dis_list = [3,5,6,1,2,3]
ord_list = dis_list[:]
ord_list.sort()
print(f"Desordenada={dis_list}\nOrdenada={ord_list}")
# 4. Part 4 - Consultes sobre la llista

#3.3. A partir de la llista = [3,5,6,1,2,3], crea una altra llista
# amb els valors ordenats. Comprova com ha quedat cada una de les #llistes
dis_list = [3,5,6,1,2,3]
ord_list = dis_list.copy()
ord_list.sort()
print(f"Desordenada={dis_list}\nOrdenada={ord_list}")
# 4. Part 4 - Consultes sobre la llista

#

# 4.1. Compta quantes
contador = notes.count(6)
print(f"tenim {contador} aparicions del 6 dins les notes")

# 4.2. Busca la posició (índex) del valor 9

#el index te muestra lo primero que aparace del valor deseado en la lista
position = notes.index(9)

print(f"El primer 9 es troba a la posicion ={position}")

# 4.3. Calcula la longitud de la llista amb len()
num_notes = len(notes)
print(f"tenim {num_notes} introuides")

# 4.4. Calcula la suma de totes les notes amb sum(
num_notes = sum(notes)
print(f"El sumatori es {num_notes} introuides")
# 4.5. Calcula la nota màxima i la nota mínima
max_notes = max(notes)
min_notes = min(notes)
print(f"Nota maxima={max_notes}\nNota minima={min_notes}")

# 4.6. Calcula la nota mitjana (suma / longitud) i mostra-la amb 2 decimals

print(notes)
#nota_avg = sum_notes / num_notes
#print(f"Nota Mitjana: {nota_avg: .2f}")


# 5. Part 5 - Concatenació i tall (slicing)

# 5.1. Crea una segona llista notes_recuperacio = [4, 8]
#i concatena-la amb notes fent servir l'operador +,
#guardant el resultat en una nova llista notes_totals

notes_recuperacio = [5,8]

notes_totals = notes + notes_recuperacio
print(f"Notes: {notes}; Notes_Recu: {notes_recuperacio}")
print(notes_totals)

# 5.2. Mostra nomes els 3 primers elements de notes_totals
print(f"{notes_totals[0:3]}")

# 5.3. Mostra nomes els 2 últims elements de notes_totals
print(f"{notes_totals[-2:]}")

# 5.4. Mostra els elements de la posició 1 a la 4 (sense incloure la 4)

print (f"{notes_totals [1:4]}")

# 5.5. Mostra la llista notes_totals invertida fent servir [ ::- 1]
#(sense modificar la llista original)
print(f"{notes_totals[::-1]}")


# 6. Part 6 - Iteració
#

# 6.1. Recorre notes totals amb un for x in llista: i imprimeix cada nota

for nota in notes_totals:
    print(nota)

for _ in range(5):
    print("Hola"

# 6.2. Recorre notes_totals amb enumerate() i imprimeix
#"Alumne 0: nota", "Alumne 1: nota", etc.

for alumne_ind,nota in enumerate (notes_totals):
    print(f"Alumne {alumne_ind+1}: {nota}")

print(list(enumerate(notes_totals)))
#numerar una lista de elementos, usar el enumerate


notes_totals += [4,3,2]
# 6.3. Amb el mateix enumerate(), imprimeix només les notes que siguin
#aprovat (>=5), indicant la posició

for alumne_ind,nota in enumerate (notes_totals):
    if nota >=5:
        print(f"Alumne {alumne_ind}: {nota}")
    else:
        print(f"alumne {alumne_ind}: suspes")
# se repite el codigo
#print(f"Alumne {alumne_ind}: {nota}")
#print(f"alumne {alumne_ind}: suspes")



# 6.4 ternaria cuando el if esta en una linea. primero que sea verdad, condicion y caso de falso.
for alumne_ind,nota in enumerate(notes_totals):
    print(f"alumne {alumne_ind}: {nota if nota>=5 else "suspes"}")

#9.1.2 Operadores IN I NOT IN

#9.1.3 SLICING

#9.2 TUPLES en lugar de claudatos, iran en entre parentesis, es un tipo de dato inmutable y una lista en notable (se usan para lo mismo). los elementos que son notables ocupan mas momoria. inmutable es que no puedes modificar su valor.

llista = [1,2,3,4]
tupla = (1,2,3,4)

#añadir un elemento a la lista
llista.append(5)
print(llista)

#en una tupla
print("*"*10)
for valor in tupla:
    print(valor)
       
#9.2.1 Exercici tuples
#TUPLES: ELS DIES DE LA SETMANA

#1. Part 1: Creacio i acces basic
#1.1. Crea una tupla dies amb els set dies de la setmana, començant per "Dilluns".


dia_setmana = ("Dilluns","Dimarts","Dimecres","Dijous","Divendres","Disabte","Diumenge")
for dia in dia_setmana:
    print(f"El dia de la semana es {dia}") 

#1.2. Mostra la longitud de la tupla dies amb len().
print("-"*50)

print(f"La longitud de la semana es {len(dia_setmana)}")    

#1.3. Accedeix i mostra el primer dia (índex 0).
print("-"*50)

print(f"El primer dia es {dia_setmana[0]}")

#1.4. Accedeix i mostra el quart dia (index 3).

print(f"El primer dia es {dia_setmana[3]}")


#2. Part 2: Slicing (tallar la tupla)    

#2.1. Crea una nova tupla laborables amb els 5 primers dies de dies (slicing).
print("-"*50)
dias_laborables = ("Dilluns","Dimarts","Dimecres","Dijous","Divendres","Disabte","Diumenge")

print(f"Yo chambeo en los dias {dias_laborables[0:5]}")

#2.2. Crea una nova tupla cap de setmana amb els 2 últims dies de dies (slicing).
print("-"*50)

print(f"Yo chambeo en los dias {dias_laborables[-2:]}")

#3. Part 3: Comprovar, comptar i buscat


#3.1. Comprova si "Dimecres" es dins de la tupla dies fent servir in.

print(f"El dia" if "Miecoles" in dias_laborables else "No tenim miercoles") 

#3.2. Comprova si "Gener" es dins de la tupla dies fent servir in.

print("Tenemos enego" if "enero" in dias_laborables else "no tenemos enero")

#3.3. Compta quantes vegades apareix "Diumenge" a la tupla dies amb .count().
print(dia_setmana.count("Diumenge"))
#3.4. Busca la posició (índex) del dia "Divendres" amb .index().
#4. Part 4: Iteracio

#4.1. Recorre la tupla dies amb un for dia in dies: i imprimeix cada dia.
for dia in dia_setmana:
    print(dia)

#5. Part 5: Desempaquetar valors

Dilluns,Dimarts,Dimecres,Dijous,Divendres,Disabte,Diumenge = dia_setmana

#5.1. Desempaqueta els 7 elements de la tupla dies en 7 variables (dl, dm, dx, di, dv,
#ds, dg).
#5.2. Mostra el valor de la variable corresponent a "Divendres".
#5.3. Mostra el valor de la variable corresponent a "Diumenge".

#6. Part 6: Immutabilitat
#6.1. Intenta modificar el primer element de la tupla dies assignant-hi el valor "Festiu"
#(per exemple dies[0] = "Festiu") i observa que passa.
#6.2. Explica, en un comentari, quin error dona Python i per que passa això amb les
#tuples.


#9.3 SET un conjunto matematico no puede tener elementos repetidos,
# un conjunto de elementos no tiene un ordene establecido

conjunt = {1,2,3,3,5}

#tambien se puede definir asi

conjunt_a = {1,2,3}
conjunt_b = {3,4,5}

conjunt_a.add(4)
#eliminar un valor

#conjunt_a.remove(4)
#print(conjunt_a)
#conjunt_a.discard(4)
#print(conjunt_a)
#borrar toda la lista es .clear


print(len(conjunt_a))

#para hacer la union
conjunt_c = conjunt_a.union(conjunt_b)
print(conjunt_c)

conjunt_a.add(4)
#intsersecion "los que coinciden"
conjunt_c = conjunt_a.union(conjunt_b)
print(conjunt_c)


#los que estan en el primero y los que no estan en el segundo
conjunt_c = conjunt_a.difference(conjunt_b)
print(conjunt_c)

#el cunjunto a esta dentro del conjunto b?
conjunt_c = conjunt_a.issubset(conjunt_b)
print(conjunt_c)

#al reves
conjunt_c = conjunt_a.issuperset(conjunt_b)
print(conjunt_c)

log = [
    "HTPP 404",
    "HTPP 404",
    "HTPP 404",
    "HTPP 404",
    "HTPP 404",
    "HTPP 503",
    "HTPP 404",
    "HTPP 404",
    "HTPP 404",
    "HTPP 500",
    "HTPP 404",
    "HTPP 404",
    "HTPP 404",
    "HTPP 404",
    "HTPP 404",
    "HTPP 404",
    "HTPP 404",
]

#para ordenarlo hay que convertirlo en una lista y el sort lo ordena
erros_diferentes = list(set(log))
erros_diferentes = list.sort

print(erros_diferentes)



#1. CADENA es un conjunto de caracteres
#
#
#

frase = "            la meitat de la classe vindra al Juny com a minim"
for lletra in frase:
    print(lletra)

print(frase.capitalize())
print(frase.title())

#eliminar espacio "prederteminado borra los espacio del al principio y al final"
# tambien puede borrar un caracter o cadena que se le indique o cadena "palabra"
# para borrar la ultima palabra es frase.rstrip(minim)
print(frase.strip())

# para substituir 

print (frase.replace("Juny", "setembre"))
"""

# ============================================================
# EXERCICI — CADENES DE TEXT: FITXES DE CLIENTS
# ============================================================
# Context: A Distribucions Mediterrània reben les dades dels clients
# escrites de qualsevol manera (majúscules, minúscules, espais de més...)
# i cal netejar-les i processar-les abans d'entrar-les al sistema.

# 1. Part 1: Creació i neteja bàsica
# ------------------------------------------------------------

# 1.1. Crea una variable nom_client amb el text "   bar montserrat   "
#      (amb espais de més als dos costats)


nom_client = ("   bar montserrat   ")

# 1.2. Elimina els espais dels extrems amb .strip() i guarda el resultat a nom_net

nom_net = nom_client.strip()
print(nom_client)    

# 1.3. Converteix nom_net a majúscules amb .upper()

print(nom_net.upper())

# 1.4. Converteix nom_net de manera que només la primera lletra sigui
#      majúscula, amb .capitalize()

print(nom_net.capitalize())

# 1.5. Calcula la longitud del text nom_net amb len()

longitud = len(nom_client)
print(longitud)

# 2. Part 2: Cerca i substitució
# ------------------------------------------------------------

# 2.1. Comprova si la paraula "montserrat" és dins de nom_net fent servir in

print ("Tenermos Montserrat "Montserrat" if "montserra in nom_net elser "no lo tenemos""    )

# 2.2. Busca la posició on comença la paraula "montserrat" dins de
#      nom_net amb .find()


# 2.3. Substitueix "Bar" per "Restaurant" a nom_net amb .replace()
#      i guarda-ho a nom_actualitzat


# 2.4. Comprova si nom_net comença per "Bar" amb .startswith()


# 3. Part 3: Dividir i unir
# ------------------------------------------------------------

# 3.1. Tens aquesta línia de comanda en format text.
#      Divideix-la pel caràcter , amb .split() i guarda el resultat a dades
linia = "Oli d'oliva,10,145.00"


# 3.2. Accedeix per separat al producte, la quantitat i l'import
#      des de la llista dades (recorda que et queden com a str)


# 3.3. Crea una llista productes i uneix-la en un sol text
#      separat per " - " amb .join()
productes = ["Oli", "Arròs", "Pasta", "Vi"]


# 4. Part 4: Comptar i comprovar
# ------------------------------------------------------------

# 4.1. Compta quantes vegades apareix la lletra "a" a nom_net amb .count()


# 4.2. Comprova si la variable codi_postal conté només xifres amb .isdigit()
codi_postal = "08401"


# 4.3. Comprova si la variable nom_client_prova conté només lletres
#      amb .isalpha(). Raona el resultat
nom_client_prova = "Bar123"


# 5. Part 5: Tallar i repetir
# ------------------------------------------------------------

# 5.1. Mostra només els 3 primers caràcters de nom_net fent servir
#      slicing ([0:3])


# 5.2. Mostra els últims 4 caràcters de nom_net


# 5.3. Crea una línia separadora fent "-" * 20 i mostra-la


# 6. Part 6: Formatar text (f-strings)
# ------------------------------------------------------------

# 6.1. Amb les variables producte, preu i quantitat, crea un f-string
#      que mostri: "Has comprat 10 unitats de Oli d'oliva a 4.5€ cada una"
producte = "Oli d'oliva"
preu = 4.5
quantitat = 10


# 6.2. Calcula el total (preu * quantitat) dins del mateix f-string
#      i mostra'l amb 2 decimals: f"{total:.2f}"

