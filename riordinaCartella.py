import os
import shutil
from tkinter import Tk, filedialog

def seleziona_cartella():
    # Inizializziamo Tkinter e nascondiamo la finestra principale vuota
    root = Tk()
    root.withdraw()
    # Portiamo la finestra di dialogo in primo piano
    root.attributes('-topmost', True)
    
    print("Seleziona la cartella da riordinare tramite la finestra che si è aperta...")
    cartella = filedialog.askdirectory(title="Seleziona la cartella da riordinare")
    
    root.destroy() # Chiudiamo Tkinter correttamente
    return cartella

def riordina_cartella(percorso_cartella):
    if not percorso_cartella:
        print("Operazione annullata: nessuna cartella selezionata.")
        return

    categorie = {
        "Immagini": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
        "Documenti": [".pdf", ".doc", ".docx", ".txt", ".xlsx", ".pptx"],
        "Video": [".mp4", ".avi", ".mkv", ".mov"],
        "Audio": [".mp3", ".wav", ".flac"],
        "Archivi": [".zip", ".rar", ".7z", ".tar"]
    }

    print(f"Analisi di: {percorso_cartella}...\n")

    contatore = 0
    for nome_file in os.listdir(percorso_cartella):
        percorso_completo_file = os.path.join(percorso_cartella, nome_file)

        if os.path.isdir(percorso_completo_file):
            continue

        _, estensione = os.path.splitext(nome_file)
        estensione = estensione.lower()

        for cartella_destinazione, estensioni_valide in categorie.items():
            if estensione in estensioni_valide:
                percorso_nuova_cartella = os.path.join(percorso_cartella, cartella_destinazione)
                
                if not os.path.exists(percorso_nuova_cartella):
                    os.makedirs(percorso_nuova_cartella)
                
                shutil.move(percorso_completo_file, os.path.join(percorso_nuova_cartella, nome_file))
                print(f"Spostato: {nome_file} -> {cartella_destinazione}/")
                contatore += 1
                break

    print(f"\nFatto! Ho spostato {contatore} file.")

# --- AVVIO DEL PROGRAMMA ---
cartella_scelta = seleziona_cartella()
riordina_cartella(cartella_scelta)