from keyboard import is_pressed, write
from time import sleep, time

# Diccionario para almacenar cuándo se empezó a presionar cada tecla
key_press_times = {}
# Variable para evitar repeticiones mientras se mantiene la tecla presionada
guion_largo_activado = False
comilla_angular_activado = False
cuadrado_modal_activado = False # = cajita
rombo_modal_activado = False
def detectar_guion_largo():
    global guion_largo_activado
    global comilla_angular_activado
    global cuadrado_modal_activado
    global rombo_modal_activado
    # AltGr suele ser Ctrl + Alt en la mayoría de teclados
    if is_pressed("alt") or (is_pressed("Ctrl") and is_pressed("alt")):
        if (is_pressed("-")) and (not guion_largo_activado):
            write("—")  # Guion largo (em dash)
            guion_largo_activado = True
        elif (is_pressed("<") or is_pressed(">") or is_pressed("z")) and (not comilla_angular_activado):
            write("«»")
            comilla_angular_activado = True
        elif (is_pressed("c")) and (not cuadrado_modal_activado):
            write("□")
            cuadrado_modal_activado = True
        elif is_pressed("r") and (not rombo_modal_activado):
            write("◊")
            rombo_modal_activado = True
        else: 
            pass
        
    else:
        guion_largo_activado = False  # Se reinicia al soltar las teclas
        comilla_angular_activado = False
        cuadrado_modal_activado = False
        rombo_modal_activado = False
def main():
    while True:
        detectar_guion_largo()
        sleep(0.001)  # Reduce carga en la CPU

main()