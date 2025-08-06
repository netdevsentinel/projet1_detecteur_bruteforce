# 🔐 Détecteur local de tentatives de brute-force

Un petit script Python développé pour détecter les adresses IP effectuant trop de tentatives de connexion échouées dans un fichier de logs local.

> 🎂 Projet réalisé le 5 août 2025 — pour mon anniversaire !

---

## 🧠 Objectif

Ce projet a pour but de :
- Lire un fichier de logs contenant des connexions (réussies ou échouées)
- Détecter les IP suspectes effectuant un grand nombre de tentatives échouées
- Alerter si une IP dépasse un seuil configurable (ex: 5 tentatives)

---

## ⚙️ Fonctionnement

### 1. 📁 Fichier de logs

Le script lit un fichier texte contenant des lignes comme :

[2025-08-05 09:00:01] IP: 192.168.1.10 - Tentative échouée - utilisateur: admin
[2025-08-05 09:01:00] IP: 10.0.0.2 - Connexion réussie - utilisateur: guest

yaml
Copier
Modifier

### 2. 🔍 Analyse automatique

- Le script compte les tentatives échouées par IP
- Si une IP dépasse le seuil défini (5 par défaut), elle est signalée comme suspecte

---

## 🚀 Lancer le script

### Prérequis

- Python 3.x installé

### Exécution

```bash
python detecteur.py