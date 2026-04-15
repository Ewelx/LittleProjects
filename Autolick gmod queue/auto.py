import keyboard
import pyautogui
import time
import threading

# Variables globales
script_actif = False
thread_script = None

def executer_sequence():
    """Exécute la séquence double clic + Échap toutes les 10 secondes tant que le script est actif."""
    global script_actif
    while script_actif:
        pyautogui.press('up')  # Flèche du haut
        pyautogui.press('enter')  # Entrée
        time.sleep(10)  # Petite pause avant le clic
        pyautogui.click()  # Clic simple
        time.sleep(1)

def toggle_script():
    """Active ou désactive le script."""
    global script_actif, thread_script

    if script_actif:
        script_actif = False
        if thread_script is not None:
            thread_script.join()  # Attend la fin du thread
        print("Script désactivé.")
    else:
        script_actif = True
        thread_script = threading.Thread(target=executer_sequence)
        thread_script.start()
        print("Script activé.")

# Associer une touche au contrôle du script (par exemple F8)
keyboard.add_hotkey("F8", toggle_script)

print("Appuyez sur F8 pour activer/désactiver le script.")
keyboard.wait("esc")  # Le programme reste actif jusqu'à ce que Échap soit pressé