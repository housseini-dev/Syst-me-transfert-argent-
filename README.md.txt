# 💳 Système de Gestion de Transferts d’Argent

Application développée en Python permettant la gestion complète des transferts d'argent dans une agence.

---

## 📌 Description du Projet

Cette application permet :

- Création d’un nouveau transfert
- Paiement / Retrait d’un transfert
- Génération automatique des reçus (Envoi & Retrait)
- Consultation de l’historique des transferts
- Consultation de l’historique des paiements

L'application respecte les contraintes techniques imposées :
- Back-end : Python
- Interface : CustomTkinter
- Base de données : MySQL
- Gestion de version : Git + GitHub (Repository public)

---

## 🛠 Technologies Utilisées

- Python 3
- CustomTkinter
- MySQL
- Git & GitHub

---

## 🗄 Architecture de la Base de Données

### Tables principales :

- agent
- agence
- expediteur
- destinataire
- destination
- transferts
- paiements

Relation principale :
- Un transfert appartient à une agence
- Un transfert est créé par un agent
- Un transfert possède un expéditeur et un destinataire
- Un paiement est lié à un transfert

---

## ▶️ Installation et Exécution

1. Cloner le projet :

```bash
git clone https://github.com/housseini-dev/gestion-agence-transfert.git