// Calculateur Patterne cyclique rapide 
import sys
import math

def generer_pattern(longueur_max=5000):
    pattern = ""
    for c1 in range(ord('A'), ord('Z') + 1):
        for c2 in range(ord('a'), ord('z') + 1):
            for c3 in range(ord('0'), ord('9') + 1):
                pattern += chr(c1) + chr(c2) + chr(c3)
                if len(pattern) >= longueur_max:
                    return pattern
    return pattern

def trouver_offset(valeur_hex):
    valeur_hex = valeur_hex.replace("0x", "").replace("`", "").replace(" ", "").strip()
    raw_bytes = bytes.fromhex(valeur_hex)
    ascii_value = raw_bytes[::-1].decode('ascii', errors='ignore')
    
    print(f"[+] Valeur hexadécimale : {valeur_hex}")
    print(f"[+] Chaîne ASCII        : {ascii_value}")
    
    pattern = generer_pattern()
    offset = pattern.find(ascii_value)
    
    // la sortie tereminal
    
    if offset != -1:
        print(f"[V] OFFSET EXACT : {offset} en octet")
        print(f"[V] En hexadécimal : {hex(offset)}") 
    else:
        print("[x] Introuvable.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Commande usage : python3 patterne_calcule.py <valeur_hex>")
        print("Exemple: python3 pattere_calcule.py 6f42316f42306f42")
    else:
        trouver_offset(sys.argv[1])
