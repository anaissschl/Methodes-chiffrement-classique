import base64
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding

# Fonctions de chiffrement et déchiffrement

def generate_key():
    return os.urandom(8)  # DES = 8 bytes = 64 bits 

def des_encrypt(plaintext, key):
    iv = os.urandom(8)  # Initialisation vector
    cipher = Cipher(algorithms.TripleDES(key), modes.CBC(iv), backend=default_backend())

    padder = padding.PKCS7(64).padder()
    padded_data = padder.update(plaintext.encode()) + padder.finalize()

    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()

    return base64.b64encode(iv + ciphertext).decode()

def des_decrypt(encoded_ciphertext, key):
    data = base64.b64decode(encoded_ciphertext)
    iv = data[:8]
    ciphertext = data[8:]

    cipher = Cipher(algorithms.TripleDES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()

    unpadder = padding.PKCS7(64).unpadder()
    plaintext = unpadder.update(padded_plaintext) + unpadder.finalize()

    return plaintext.decode()

# Menu principal

def menu():
    key = None
    while True:
        print("\n--- MENU CHIFFREMENT DES ---")
        print("🔐 Choisissez une méthode de gestion de la clé :")
        print("1. Générer une clé aléatoire (plus sûr)")
        print("2. Saisir ma propre clé (8 caractères)")
        print("3. Quitter")
        choix = input("Votre choix : ")

        if choix == "1":
            key = generate_key()
            print("Clé générée (à conserver) :", base64.b64encode(key).decode())
        elif choix == "2":
            user_key = input("Entrez votre clé (8 caractères) : ")
            if len(user_key) != 8:
                print("La clé doit contenir exactement 8 caractères.")
                continue
            key = user_key.encode()
        elif choix == "3":
            print(" Au revoir !")
            break
        else:
            print("Choix invalide.")
            continue

        # Sous-menu
        while True:
            print("\nQue voulez-vous faire maintenant ?")
            print("1. Chiffrer un message")
            print("2. Déchiffrer un message")
            print("3. Revenir au choix de la clé")
            action = input("Votre choix : ")

            if action == "1":
                message = input("Entrez le texte à chiffrer : ")
                encrypted = des_encrypt(message, key)
                print("🔒 Message chiffré :", encrypted)
            elif action == "2":
                encoded = input("Entrez le texte chiffré (base64) : ")
                try:
                    decrypted = des_decrypt(encoded, key)
                    print("🔓 Message déchiffré :", decrypted)
                except Exception as e:
                    print("Erreur lors du déchiffrement :", str(e))
            elif action == "3":
                break
            else:
                print("Choix invalide.")

# Lancer le menu
if __name__ == "__main__":
    menu()
