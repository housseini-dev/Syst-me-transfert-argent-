from datetime import datetime 
import  os      

def generer_reçu_envoi(data):
    
    dossier = "reçus"
    if not os.path.exists(dossier):
        os.makedirs(dossier)
        
    nom_fichiers = f"{dossier}/RECU_ENVOI_{data['code_envoi']}.txt"
    with open(nom_fichiers, "w", encoding="utf-8") as f:
        
        f.write("=====================================\n")
        f.write("      RECU D'ENVOI DE TRANSFERT\n")
        f.write("=====================================\n\n")
        
        f.write(f"Agence : {data['nom_agence']}\n")
        f.write(f"Date   : {datetime.now()}\n")
        f.write(f"Agent  : {data['nom_agent']} {data['prenom_agent']}\n\n")

        
        f.write(f"Code Envoi : {data['code_envoi']}\n\n")
        
        f.write("----expediteur----\n")
        f.write(f"{data['nom_expediteur']} {data['prenom_expediteur']}\n\n")
        
        f.write("----destinataire----\n")
        f.write(f"{data['nom_destinataire']} {data['prenom_destinataire']}\n\n")
        f.write(f"Destination : {data['ville_destination']} - {data['pays_destination']}\n\n")
         
        f.write("---- DETAILS ----\n")
        f.write(f"Montant : {data['montant']} FCFA\n")
        f.write(f"Frais   : {data['frais']} FCFA\n")

        total = float(data["montant"]) + float(data["frais"])
        f.write(f"Total   : {total} FCFA\n")

        f.write("Signature Agent: _____________\n")
        
    print(" Reçus d'envoi généré")
        
        
def generer_reçu_retrait(data):
    dossier = "recus"
    if not os.path.exists(dossier):
        os.makedirs(dossier)
        
    nom_fichier = f"{dossier}/RECU_RETRAIT_{data['code_envoi']}.txt"
    
    with open(nom_fichier, "w", encoding="utf-8") as f:
        
        f.write("=====================================\n")
        f.write("         RECU DE RETRAIT\n")
        f.write("=====================================\n\n")
        
        f.write(f"Agence : {data['nom_agence']}\n")
        f.write(f"Date   : {datetime.now()}\n")
        f.write(f"Agent  : {data['nom_agent']} {data['prenom_agent']}\n\n")

        
        f.write(f"Code Envoi : {data['code_envoi']}\n\n")
        
        f.write("---- BENEFICIAIRE ---- \n")
        f.write(f"{data['nom_destinataire']} {data['prenom_destinataire']}\n\n")
        
        f.write(f"---- DETAILS ----\n")
        f.write(f"Montant payé : {data['montant']} FCFA\n")
        f.write(f"Statut : PAYE\n\n")
        
        f.write(f"signqture bénéficiaire: _______________\n")
        f.write("signature agent: ________________________\n")
    
    print(" Reçus généré")