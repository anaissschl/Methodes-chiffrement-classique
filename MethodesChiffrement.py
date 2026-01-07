# Importation des modules nécessaires
import tkinter as tk
from tkinter import messagebox
import string

# Fonctions de Chiffrement

def cesar_encrypt(text, key):
    result = ""
    for char in text:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            result += chr((ord(char) - offset + int(key)) % 26 + offset)
        else:
            result += char
    return result

def cesar_decrypt(text, key):
    return cesar_encrypt(text, -int(key))

def vigenere_encrypt(text, key):
    key = key.upper()
    result = ""
    key_index = 0
    for char in text:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            k = ord(key[key_index % len(key)]) - 65
            result += chr((ord(char) - offset + k) % 26 + offset)
            key_index += 1
        else:
            result += char
    return result

def vigenere_decrypt(text, key):
    key = key.upper()
    result = ""
    key_index = 0
    for char in text:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            k = ord(key[key_index % len(key)]) - 65
            result += chr((ord(char) - offset - k) % 26 + offset)
            key_index += 1
        else:
            result += char
    return result

def playfair_encrypt(text, key):
    def generate_matrix(key):
        key = "".join(sorted(set(key), key=key.index)).replace("J", "I")
        alphabet = string.ascii_uppercase.replace("J", "")
        key += ''.join([c for c in alphabet if c not in key])
        return [list(key[i:i+5]) for i in range(0, 25, 5)]

    def format_text(text):
        text = text.upper().replace("J", "I").replace(" ", "")
        formatted = ""
        i = 0
        while i < len(text):
            char1 = text[i]
            char2 = text[i+1] if i + 1 < len(text) else 'X'
            if char1 == char2:
                formatted += char1 + 'X'
                i += 1
            else:
                formatted += char1 + char2
                i += 2
        if len(formatted) % 2 != 0:
            formatted += 'X'
        return formatted

    def find_position(char, matrix):
        for i, row in enumerate(matrix):
            for j, c in enumerate(row):
                if c == char:
                    return i, j

    matrix = generate_matrix(key.upper())
    text = format_text(text)
    result = ""

    for i in range(0, len(text), 2):
        a, b = text[i], text[i+1]
        ax, ay = find_position(a, matrix)
        bx, by = find_position(b, matrix)

        if ax == bx:
            result += matrix[ax][(ay+1)%5] + matrix[bx][(by+1)%5]
        elif ay == by:
            result += matrix[(ax+1)%5][ay] + matrix[(bx+1)%5][by]
        else:
            result += matrix[ax][by] + matrix[bx][ay]
    return result

def playfair_decrypt(text, key):
    def generate_matrix(key):
        key = "".join(sorted(set(key), key=key.index)).replace("J", "I")
        alphabet = string.ascii_uppercase.replace("J", "")
        key += ''.join([c for c in alphabet if c not in key])
        return [list(key[i:i+5]) for i in range(0, 25, 5)]

    def find_position(char, matrix):
        for i, row in enumerate(matrix):
            for j, c in enumerate(row):
                if c == char:
                    return i, j

    matrix = generate_matrix(key.upper())
    result = ""

    for i in range(0, len(text), 2):
        a, b = text[i], text[i+1]
        ax, ay = find_position(a, matrix)
        bx, by = find_position(b, matrix)

        if ax == bx:
            result += matrix[ax][(ay-1)%5] + matrix[bx][(by-1)%5]
        elif ay == by:
            result += matrix[(ax-1)%5][ay] + matrix[(bx-1)%5][by]
        else:
            result += matrix[ax][by] + matrix[bx][ay]
    return result

def polybee_encrypt(text):
    grid = [['A', 'B', 'C', 'D', 'E'],
            ['F', 'G', 'H', 'I', 'K'],
            ['L', 'M', 'N', 'O', 'P'],
            ['Q', 'R', 'S', 'T', 'U'],
            ['V', 'W', 'X', 'Y', 'Z']]
    char_pos = {c: (i, j) for i, row in enumerate(grid) for j, c in enumerate(row)}
    text = text.upper().replace("J", "I").replace(" ", "")
    result = ""
    for c in text:
        if c in char_pos:
            i, j = char_pos[c]
            result += str(i+1) + str(j+1) + " "
    return result.strip()

def polybee_decrypt(code):
    grid = [['A', 'B', 'C', 'D', 'E'],
            ['F', 'G', 'H', 'I', 'K'],
            ['L', 'M', 'N', 'O', 'P'],
            ['Q', 'R', 'S', 'T', 'U'],
            ['V', 'W', 'X', 'Y', 'Z']]
    result = ""
    code = code.replace(" ", "")
    for i in range(0, len(code), 2):
        row = int(code[i]) - 1
        col = int(code[i+1]) - 1
        result += grid[row][col]
    return result
    


    
def encrypt():
    text = input_text.get("1.0", tk.END).strip()
    key = key_entry.get().strip()
    method = method_var.get()
    if not text:
        messagebox.showwarning("Erreur", "Veuillez entrer un texte à chiffrer.")
        return
    if method in ["Polybee"] :
        if key :
            messagebox.showwarning("Erreur", "Cet algorithme de chiffrement se fait sans clé !")
            return
        if not text.isalpha() :
            messagebox.showwarning("Erreur", "Le texte à chiffrer doit etre un ou une chaine de caractères.")
            return
    if method == "César":
        if not key:
            messagebox.showwarning("Erreur", "Veuillez entrer une clé !\n La clé doit être un chiffre ou un nombre.")
            return
        if not key.isdigit():
            messagebox.showwarning("Erreur", "Clé invalide pour César !\n La clé doit être un **nombre entier**, sans lettres.")
            return
    if method in ["Vigenère", "Playfair"]:
        if not key:
            messagebox.showwarning("Erreur", "Veuillez entrer une clé !\n La clé doit être une chaîne de lettres.")
            return
        if not key.isalpha():
            messagebox.showwarning("Erreur", "Clé invalide pour " + method + " !\n La clé doit contenir **uniquement des lettres**, sans chiffres ni symboles.")
            return
    

    if method == "César":
        output = cesar_encrypt(text, key)
    elif method == "Vigenère":
        output = vigenere_encrypt(text, key)
    elif method == "Playfair":
        output = playfair_encrypt(text, key)
    elif method == "Polybee":
        output = polybee_encrypt(text)
    else:
        output = "Méthode non reconnue."

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, output)
    
def verifier_entree(text):
    text = text.strip().replace(" ", "")  # supprime les espaces

    # Vérifier que le texte contient uniquement des chiffres entre 1 et 5
    if not all(c in "12345" for c in text):
        messagebox.showwarning("Erreur", "Seuls les chiffres de 1 à 5 sont autorisés (pas de 6, 7, 8, 9, 0).")
        return False

    # Vérifier que la longueur est paire
    if len(text) % 2 != 0:
        messagebox.showwarning("Erreur", "Le nombre total de chiffres doit être pair (groupes de 2).")
        return False

    return True

def decrypt():
    text = input_text.get("1.0", tk.END).strip()
    key = key_entry.get().strip()
    method = method_var.get()
    if not text:
        messagebox.showwarning("Erreur", "Veuillez entrer un texte à déchiffrer.")
        return
    if method in ["Polybee"] :
        if key :
            messagebox.showwarning("Erreur", "Cet algorithme de chiffrement se fait sans clé !")
            return
        if not text.isdigit() :
            messagebox.showwarning("Erreur", "Le texte à déchiffrer doit etre des nombres.")
            return
        verifier_entree(text)
        
    if method == "César":
        if not key:
            messagebox.showwarning("Erreur", "Veuillez entrer une clé !\n La clé doit être un chiffre ou un nombre.")
            return
        if not key.isdigit():
            messagebox.showwarning("Erreur", "Clé invalide pour César !\n La clé doit être un **nombre entier**, sans lettres.")
            return
    if method in ["Vigenère", "Playfair"]:
        if not key:
            messagebox.showwarning("Erreur", "Veuillez entrer une clé !\n La clé doit être une chaîne de lettres.")
            return
        if not key.isalpha():
            messagebox.showwarning("Erreur", "Clé invalide pour " + method + " !\n La clé doit contenir **uniquement des lettres**, sans chiffres ni symboles.")
            return

    if method == "César":
        output = cesar_decrypt(text, key)
    elif method == "Vigenère":
        output = vigenere_decrypt(text, key)
    elif method == "Playfair":
        output = playfair_decrypt(text, key)
    elif method == "Polybee":
        output = polybee_decrypt(text)
    else:
        output = "Méthode non reconnue."

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, output)

# GUI

root = tk.Tk()
root.title("Application de Chiffrement / Déchiffrement")

# Pour prendre tout l'ecran
root.state('zoomed')  # ou root.attributes('-fullscreen', True) sur Linux/macOS

#  Couleurs & Style
bg_color = "#f0f4f8"
entry_bg = "#ffffff"
btn_bg = "#4a90e2"
btn_fg = "#ffffff"
font_style = ("Helvetica", 12)

root.configure(bg=bg_color)

# Style pour l'interface

tk.Label(root, text="Texte à chiffrer / déchiffrer :", bg=bg_color, font=font_style).pack(pady=5)
input_text = tk.Text(root, height=7, width=100, font=font_style, bg=entry_bg)
input_text.pack(pady=5)

tk.Label(root, text="Clé (si nécessaire) :", bg=bg_color, font=font_style).pack(pady=5)
key_entry = tk.Entry(root, width=50, font=font_style, bg=entry_bg)
key_entry.pack(pady=5)

tk.Label(root, text="Méthode :", bg=bg_color, font=font_style).pack(pady=5)
method_var = tk.StringVar(value="César")
method_menu = tk.OptionMenu(root, method_var, "César", "Vigenère", "Playfair", "Polybee")
method_menu.config(font=font_style, bg="#e0e0e0")
method_menu.pack(pady=5)

frame = tk.Frame(root, bg=bg_color)
frame.pack(pady=20)

encrypt_button = tk.Button(frame, text="🔐 Chiffrer", command=encrypt, font=font_style,
                           bg=btn_bg, fg=btn_fg, padx=20, pady=5)
encrypt_button.grid(row=0, column=0, padx=20)

decrypt_button = tk.Button(frame, text="🔓 Déchiffrer", command=decrypt, font=font_style,
                           bg=btn_bg, fg=btn_fg, padx=20, pady=5)
decrypt_button.grid(row=0, column=1, padx=20)

tk.Label(root, text="Résultat :", bg=bg_color, font=font_style).pack(pady=5)
output_text = tk.Text(root, height=7, width=100, font=font_style, bg=entry_bg)
output_text.pack(pady=5)

root.mainloop()