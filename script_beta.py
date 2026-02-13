
#==================
#  PROGETTO BETA  #
#==================
import sys, os
from gpiozero import MotionSensor
#? import audio library for rpi
#? import projector library for rpi

attempts = 10; #numero massimo di avvii

print("[*] Inizializzazione Sensore...")
pir = MotionSensor(pin=14, pull_up=False)

def start_projector():
    #? projector starter code

def start_audio():
    #? projector starter code

# finche il numero di avvi è maggiore o uguale a  1 e minore di 10 esegue
while start >= 1 and start <= attempts:
    if pir.is_active: #se il sensore è attivo
        print("[!] Sensore Attivo)
        pir.wait_for_motion(timeout=30)# sospende il programma fino al rilevamento o allo scadere del timeout (30sec)
        print("[*] In Attesa di rilevamento")
        pir.when_motion #
        if pir.motion_detected: #se il sensore rileva un movimento
            print("[+] Movimento Rilevato")
            #?funzione che attiva il proiettore
            #?funzione che attiva l'audio
        else:
            print("[-] Nessun Movimento Rilevato")
            break

        continue
    else:
        print("[-] Sensore Non Attivo")
        break
    continue
