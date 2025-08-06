import re
from collections import defaultdict

fichier_logs = r"D:\Cybersecurite\detecteur_bruteforce\logs.txt"
seuil_tentatives = 5

tentatives = defaultdict(int)

print("📄 Lecture du fichier de logs...")

with open(fichier_logs, "r", encoding="utf-8") as fichier:
    for ligne in fichier:
        print(f"📚 Ligne lue : {ligne.strip()}")
        if "Tentative échouée" in ligne:
            match = re.search(r'IP: (\d+\.\d+\.\d+\.\d+)', ligne)
            if match:
                ip = match.group(1)
                tentatives[ip] += 1
                print(f"➕ Tentative échouée détectée : {ip} ({tentatives[ip]} fois)")

print("\n🚨 IPs suspectes détectées (tentatives > {}):".format(seuil_tentatives))
trouve = False
for ip, count in tentatives.items():
    if count > seuil_tentatives:
        print(f" - {ip} : {count} tentatives échouées")
        trouve = True

if not trouve:
    print("Aucune IP suspecte détectée.")
