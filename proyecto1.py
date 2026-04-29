from tkinter import*
import os
from os import path
import random 

ventana=Tk()
ventana.title("poketec")
ventana.minsize(1000,600)
ventana.resizable(width=NO, height=NO)

# --- VARIABLES GLOBALES ---
puntos_partida = 0
indice_pokemon_rival = 0
hp_actuales_usuario = [0, 0, 0] 
indice_activo = 0 

def cargar_puntajes_dict():
    puntajes = {}
    if path.exists("puntajes.txt"):
        with open("puntajes.txt", "r") as f:
            for linea in f:
                if ":" in linea:
                    u, p = linea.strip().split(":")
                    puntajes[u] = int(p)
    return puntajes

def guardar_puntaje(usuario, puntos):
    if not usuario: usuario = "Anonimo"
    puntajes = cargar_puntajes_dict()
    if usuario in puntajes:
        if puntos > puntajes[usuario]: puntajes[usuario] = puntos
    else: puntajes[usuario] = puntos
    with open("puntajes.txt", "w") as f:
        for u, p in puntajes.items(): f.write(f"{u}:{p}\n")

def mostrar_historico():
    v_puntos = Toplevel(ventana)
    v_puntos.title("Puntajes")
    v_puntos.geometry("250x300")
    lista = cargar_puntajes_dict()
    ordenados = sorted(lista.items(), key=lambda x: x[1], reverse=True)
    for u, p in ordenados:
        Label(v_puntos, text=f"{u}: {p}").pack()

C_principal = Canvas(ventana, width=1000, height=600, bg='black')
C_principal.place(x=0, y=0)

L_about1= Label(C_principal, text = "INGRESE NOMBRE DE USUARIO", font=('Sans-Serif', 10),bg= 'black', fg = 'orange')
L_about1.place(x=25,y=50)
L_about2= Label(C_principal, text = "SELECCIONE UN PERSONAJE", font=('Sans-Serif', 10),bg= 'black', fg = 'orange')
L_about2.place(x=550,y=50)
L_about3= Label(C_principal, text = "SELECCIONE UN POKEMÓM", font=('Sans-Serif', 10),bg= 'black', fg = 'orange')
L_about3.place(x=120,y=250)

def cargar_img(nombre):
    ruta  = path.join('Recursos_p1/', nombre)
    img = PhotoImage(file=ruta)
    return img

C_principal.fondo = cargar_img('fondop.png')
C_principal.create_image(0, 0, anchor=NW, image=C_principal.fondo)

def cargar_imgp(nombre):
    ruta  = path.join('Recursos_p1/', nombre)
    img = PhotoImage(file=ruta)
    return img.subsample(4, 4)

C_principal.p1 = cargar_imgp('per1.png')
C_principal.create_image(300, 45, anchor=NW, image=C_principal.p1)
C_principal.p2 = cargar_imgp('per2.png')
C_principal.create_image(450, 45, anchor=NW, image=C_principal.p2)
C_principal.p3 = cargar_imgp('per3.png')
C_principal.create_image(600, 45, anchor=NW, image=C_principal.p3)
C_principal.p4 = cargar_imgp('per4.png')
C_principal.create_image(750, 45, anchor=NW, image=C_principal.p4)

def img_batalla1(): global personaje_elegido_ruta; personaje_elegido_ruta = 'per1.png'
def img_batalla2(): global personaje_elegido_ruta; personaje_elegido_ruta = 'per2.png'
def img_batalla3(): global personaje_elegido_ruta; personaje_elegido_ruta = 'per3.png'
def img_batalla4(): global personaje_elegido_ruta; personaje_elegido_ruta = 'per4.png'

btn_seleccion= []
Btn_s1 = Button(ventana, text='seleccionar',command =img_batalla1, width=10); Btn_s1.place(x=400, y=280); btn_seleccion.append(Btn_s1)
Btn_s2 = Button(ventana, text='seleccionar',command =img_batalla2, width=10); Btn_s2.place(x=550, y=280); btn_seleccion.append(Btn_s2)
Btn_s3 = Button(ventana, text='seleccionar',command =img_batalla3, width=10); Btn_s3.place(x=700, y=280); btn_seleccion.append(Btn_s3)
Btn_s4 = Button(ventana, text='seleccionar',command =img_batalla4, width=10); Btn_s4.place(x=850, y=280); btn_seleccion.append(Btn_s4)

E_nombre = Entry(ventana, width=20, font=('Sans-Serif', 10)); E_nombre.place(x=25, y=80)

pokemones_elegidos=[]
btn1 = None; btn2 = None; btn3 = None
id1 = None; id2 = None; id3 = None

X_COMBATE=280 
Y_COMBATE =350      
X_RESERVA = [610, 730, 850]        
Y_RESERVA = 410

def restablecer_vida_pokemon(indice_nuevo):
    global hp_actual, hp_maximo, defensa_actual, ataque_actual, indice_activo, hp_actuales_usuario
    hp_actuales_usuario[indice_activo] = hp_actual
    indice_activo = indice_nuevo
    nombre_img = pokemones_elegidos[indice_nuevo]
    stats = DATOS_POKEMON[nombre_img]
    hp_maximo = stats['vida']
    hp_actual = hp_actuales_usuario[indice_nuevo] 
    defensa_actual = stats['defensa']
    ataque_actual = stats['ataque']
    nuevo_ancho = (hp_actual / hp_maximo) * 200
    C_batalla.coords(barra_verde, 300, 550, 300 + nuevo_ancho, 580)
    porcentaje = (hp_actual / hp_maximo) * 100
    color = "blue" if porcentaje > 50 else "yellow" if porcentaje > 20 else "red"
    C_batalla.itemconfig(barra_verde, fill=color)

def enviar_p1():
    if hp_actuales_usuario[0] > 0:
        C_batalla.coords(id1, X_COMBATE, Y_COMBATE)
        if id2: C_batalla.coords(id2, X_RESERVA[1], Y_RESERVA)
        if id3: C_batalla.coords(id3, X_RESERVA[2], Y_RESERVA)
        restablecer_vida_pokemon(0)

def enviar_p2():
    if hp_actuales_usuario[1] > 0:
        C_batalla.coords(id2, X_COMBATE, Y_COMBATE)
        if id1: C_batalla.coords(id1, X_RESERVA[0], Y_RESERVA)
        if id3: C_batalla.coords(id3, X_RESERVA[2], Y_RESERVA)
        restablecer_vida_pokemon(1)

def enviar_p3():
    if hp_actuales_usuario[2] > 0:
        C_batalla.coords(id3, X_COMBATE, Y_COMBATE)
        if id1: C_batalla.coords(id1, X_RESERVA[0], Y_RESERVA)
        if id2: C_batalla.coords(id2, X_RESERVA[1], Y_RESERVA)
        restablecer_vida_pokemon(2)

def esconder():
    global id1, id2, id3, btn1, btn2, btn3, barra_fondo, barra_verde
    global personaje_rival, equipo_rival, id_rival_img, barra_rival_verde
    global hp_rival_max, hp_rival_actual, defensa_rival, ataque_rival, indice_pokemon_rival
    global hp_actuales_usuario, hp_actual, hp_maximo, defensa_actual, ataque_actual

    indice_pokemon_rival = 0 
    personajes_posibles = ['per1.png', 'per2.png', 'per3.png', 'per4.png']
    pokemones_posibles = list(DATOS_POKEMON.keys())
    personaje_rival = random.choice(personajes_posibles)
    equipo_rival = random.sample(pokemones_posibles, 3) 

    C_batalla.img_per_rival = cargar_imgp(personaje_rival)
    C_batalla.create_image(750, 20, anchor=NW, image=C_batalla.img_per_rival)

    stats_r = DATOS_POKEMON[equipo_rival[0]]
    hp_rival_max = stats_r['vida']; hp_rival_actual = hp_rival_max
    defensa_rival = stats_r['defensa']; ataque_rival = stats_r['ataque']

    C_batalla.img_poke_rival = cargar_imgp2(equipo_rival[0])
    id_rival_img = C_batalla.create_image(650, 20, anchor=NW, image=C_batalla.img_poke_rival)
    C_batalla.create_rectangle(650, 200, 850, 230, fill="grey")
    barra_rival_verde = C_batalla.create_rectangle(650, 200, 850, 230, fill="orange")

    barra_fondo = C_batalla.create_rectangle(300, 550, 500, 580, fill="grey")
    barra_verde = C_batalla.create_rectangle(300, 550, 500, 580, fill="blue")
    
    nombre_usuario = E_nombre.get()
    C_principal.place_forget(); E_nombre.place_forget(); Btn_empezar.place_forget(); Btn_puntos.place_forget()
    for b in btn_seleccion: b.place_forget()
    C_batalla.place(x=0, y=0)
    
    C_batalla.img_per = cargar_imgp(personaje_elegido_ruta)
    C_batalla.create_image(100, 350, anchor=NW, image=C_batalla.img_per)
    lbl = Label(C_batalla, text=nombre_usuario, font=('Sans-Serif', 12), bg="black", fg="orange")
    C_batalla.create_window(245, 360, window=lbl)

    C_batalla.refs = [] 
    if len(pokemones_elegidos) >= 1:
        img1 = cargar_imgp2(pokemones_elegidos[0]); C_batalla.refs.append(img1)
        id1 = C_batalla.create_image(X_RESERVA[0], Y_RESERVA, anchor=NW, image=img1)
        btn1 = Button(ventana, text="P1", command=enviar_p1, width=5); btn1.place(x=675, y=560)
        hp_actuales_usuario[0] = DATOS_POKEMON[pokemones_elegidos[0]]['vida']
    if len(pokemones_elegidos) >= 2:
        img2 = cargar_imgp2(pokemones_elegidos[1]); C_batalla.refs.append(img2)
        id2 = C_batalla.create_image(X_RESERVA[1], Y_RESERVA, anchor=NW, image=img2)
        btn2 = Button(ventana, text="P2", command=enviar_p2, width=5); btn2.place(x=800, y=560)
        hp_actuales_usuario[1] = DATOS_POKEMON[pokemones_elegidos[1]]['vida']
    if len(pokemones_elegidos) >= 3:
        img3 = cargar_imgp2(pokemones_elegidos[2]); C_batalla.refs.append(img3)
        id3 = C_batalla.create_image(X_RESERVA[2], Y_RESERVA, anchor=NW, image=img3)
        btn3 = Button(ventana, text="P3", command=enviar_p3, width=5); btn3.place(x=900, y=560)
        hp_actuales_usuario[2] = DATOS_POKEMON[pokemones_elegidos[2]]['vida']

    if len(pokemones_elegidos) > 0:
        stats_ini = DATOS_POKEMON[pokemones_elegidos[0]]
        hp_maximo = stats_ini['vida']; hp_actual = hp_maximo
        defensa_actual = stats_ini['defensa']; ataque_actual = stats_ini['ataque']
    
    btn_atacar = Button(ventana, text="¡ATACAR!", command=realizar_ataque, bg="red", fg='white', font=('Arial', 12, 'bold'), width=12)
    btn_atacar.place(x=440, y=120)
    C_batalla.create_text(890, 40, text="RIVAL", fill="orange", font=("Arial", 10, "bold"))

Btn_empezar = Button(ventana, text='EMPEZAR',command =esconder, width=10); Btn_empezar.place(x=20, y=110)
Btn_puntos = Button(ventana, text='PUNTAJES', command=mostrar_historico, width=10); Btn_puntos.place(x=20, y=140)

C_batalla = Canvas(ventana, width=1000, height=600, bg='white')
def cargar_imgG(nombre):
    ruta  = path.join('Recursos_p1/', nombre); img = PhotoImage(file=ruta)
    return img.zoom(2, 2)
C_batalla.fondo = cargar_imgG('fondob.png')
C_batalla.create_image(0, 0, anchor=NW, image=C_batalla.fondo)

# --- CARGA DE POKEMONES ---
C_principal.po1 = cargar_imgp('snorlax.png')
C_principal.create_image(0, 230, anchor=NW, image=C_principal.po1)
def img_batallapo1(): pokemones_elegidos.append('snorlax.png')
Btn_po1 = Button(ventana, text='seleccionar',command =img_batallapo1, width=10); Btn_po1.place(x=85, y=420); btn_seleccion.append(Btn_po1)

def cargar_imgp_sub(nombre, sub):
    ruta  = path.join('Recursos_p1/', nombre); img = PhotoImage(file=ruta)
    return img.subsample(sub, sub)

C_principal.po2 = cargar_imgp_sub('dragonite.png', 5)
C_principal.create_image(170, 250, anchor=NW, image=C_principal.po2)
def img_batallapo2(): pokemones_elegidos.append('dragonite.png')
Btn_po2 = Button(ventana, text='seleccionar',command =img_batallapo2, width=10); Btn_po2.place(x=230, y=430); btn_seleccion.append(Btn_po2)

def cargar_imgp2(nombre):
    ruta  = path.join('Recursos_p1/', nombre); img = PhotoImage(file=ruta)
    return img.subsample(7, 7)
C_principal.po3 = cargar_imgp2('machamp.png')
C_principal.create_image(350, 290, anchor=NW, image=C_principal.po3)
def img_batallapo3(): pokemones_elegidos.append('machamp.png')
Btn_po3 = Button(ventana, text='seleccionar',command =img_batallapo3, width=10); Btn_po3.place(x=375, y=430); btn_seleccion.append(Btn_po3)

C_principal.po4 = cargar_imgp_sub('golem.png', 6)
C_principal.create_image(475, 285, anchor=NW, image=C_principal.po4)
def img_batallapo4(): pokemones_elegidos.append('golem.png')
Btn_po4 = Button(ventana, text='seleccionar',command =img_batallapo4, width=10); Btn_po4.place(x=535, y=430); btn_seleccion.append(Btn_po4)

C_principal.po5 = cargar_imgp2('flareon.png')
C_principal.create_image(650, 285, anchor=NW, image=C_principal.po5)
def img_batallapo5(): pokemones_elegidos.append('flareon.png')
Btn_po5 = Button(ventana, text='seleccionar',command =img_batallapo5, width=10); Btn_po5.place(x=680, y=430); btn_seleccion.append(Btn_po5)

C_principal.po6 = cargar_imgp2('onix.png')
C_principal.create_image(800, 285, anchor=NW, image=C_principal.po6)
def img_batallapo6(): pokemones_elegidos.append('onix.png')
Btn_po6 = Button(ventana, text='seleccionar',command =img_batallapo6, width=10); Btn_po6.place(x=850, y=430); btn_seleccion.append(Btn_po6)

C_principal.po7 = cargar_imgp('rhydon.png')
C_principal.create_image(0, 380, anchor=NW, image=C_principal.po7)
def img_batallapo7(): pokemones_elegidos.append('rhydon.png')
Btn_po7 = Button(ventana, text='seleccionar',command =img_batallapo7, width=10); Btn_po7.place(x=80, y=575); btn_seleccion.append(Btn_po7)

C_principal.po8 = cargar_imgp_sub('blastoise.png', 5)
C_principal.create_image(225, 405, anchor=NW, image=C_principal.po8)
def img_batallapo8(): pokemones_elegidos.append('blastoise.png')
Btn_po8 = Button(ventana, text='seleccionar',command =img_batallapo8, width=10); Btn_po8.place(x=280, y=575); btn_seleccion.append(Btn_po8)

C_principal.po9 = cargar_imgp('kingler.png')
C_principal.create_image(425, 375, anchor=NW, image=C_principal.po9)
def img_batallapo9(): pokemones_elegidos.append('kingler.png')
Btn_po9 = Button(ventana, text='seleccionar',command =img_batallapo9, width=10); Btn_po9.place(x=520, y=575); btn_seleccion.append(Btn_po9)

C_principal.po10 = cargar_imgp_sub('cloyster.png', 6)
C_principal.create_image(700, 435, anchor=NW, image=C_principal.po10)
def img_batallapo10(): pokemones_elegidos.append('cloyster.png')
Btn_po10 = Button(ventana, text='seleccionar',command =img_batallapo10, width=10); Btn_po10.place(x=765, y=575); btn_seleccion.append(Btn_po10)

DATOS_POKEMON = {
    'dragonite.png': {'vida': 91, 'ataque': 134, 'defensa': 95},
    'kingler.png': {'vida': 55, 'ataque': 130, 'defensa': 115},
    'machamp.png': {'vida': 90, 'ataque': 130, 'defensa': 80},
    'rhydon.png': {'vida': 115, 'ataque': 140, 'defensa': 130},
    'flareon.png': {'vida': 65, 'ataque': 130, 'defensa': 60},
    'snorlax.png': {'vida': 160, 'ataque': 110, 'defensa': 65},
    'blastoise.png': {'vida': 79, 'ataque': 83, 'defensa': 100},
    'onix.png': {'vida': 75, 'ataque': 85, 'defensa': 200},
    'golem.png': {'vida': 80, 'ataque': 120, 'defensa': 130},
    'cloyster.png': {'vida': 50, 'ataque': 95, 'defensa': 180}
}

hp_maximo = 100; hp_actual = 100; defensa_actual = 100

def ataque_enemigo_azar():
    global hp_actual, hp_maximo, defensa_actual, ataque_rival, hp_actuales_usuario, indice_activo
    
    if hp_rival_actual > 0 and hp_actual > 0:
        dano_pc = (ataque_rival / 5) / (defensa_actual / 100)
        hp_actual -= dano_pc
        if hp_actual < 0: hp_actual = 0
        hp_actuales_usuario[indice_activo] = hp_actual
        
        nuevo_ancho = (hp_actual / hp_maximo) * 200
        C_batalla.coords(barra_verde, 300, 550, 300 + nuevo_ancho, 580)
        
        if sum(hp_actuales_usuario) <= 0:
            C_batalla.create_text(500, 300, text="HAS PERDIDO", font=("Arial", 30), fill="red")

def realizar_ataque():
    global hp_rival_actual, hp_rival_max, defensa_rival, ataque_actual, barra_rival_verde, id_rival_img, equipo_rival, indice_pokemon_rival, puntos_partida, ataque_rival, hp_actual
    
    if hp_actual <= 0: return

    if hp_rival_actual > 0:
        dano_final = 25 / (defensa_rival / 100)
        hp_rival_actual -= dano_final
        if hp_rival_actual < 0: hp_rival_actual = 0
        
        nuevo_x2 = 650 + (hp_rival_actual / hp_rival_max) * 200
        C_batalla.coords(barra_rival_verde, 650, 200, nuevo_x2, 230)
        
        if hp_rival_actual <= 0:
            puntos_partida += 1
            guardar_puntaje(E_nombre.get(), puntos_partida)
            indice_pokemon_rival += 1
            if indice_pokemon_rival < 3:
                proximo = equipo_rival[indice_pokemon_rival]
                stats = DATOS_POKEMON[proximo]
                hp_rival_max = stats['vida']; hp_rival_actual = hp_rival_max
                defensa_rival = stats['defensa']; ataque_rival = stats['ataque']
                C_batalla.delete(id_rival_img)
                C_batalla.img_poke_rival = cargar_imgp2(proximo)
                id_rival_img = C_batalla.create_image(650, 20, anchor=NW, image=C_batalla.img_poke_rival)
                C_batalla.coords(barra_rival_verde, 650, 200, 850, 230)
            else:
                C_batalla.create_text(500, 300, text="HAS GANADO", font=("Arial", 30), fill="yellow")

    if hp_rival_actual > 0:
        ventana.after(1000, ataque_enemigo_azar)

ventana.mainloop()