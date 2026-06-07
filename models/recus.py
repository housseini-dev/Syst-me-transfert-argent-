import os
from datetime import datetime
from config import RECEIPTS_DIR


def _ensure_dir(subdir: str) -> str:
    path = os.path.join(RECEIPTS_DIR, subdir)
    os.makedirs(path, exist_ok=True)
    return path


def generer_recu_envoi(transfert: dict) -> str:
    folder = _ensure_dir("envoi")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(folder, f"envoi_{transfert['code_envoi']}_{timestamp}.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("=" * 52 + "\n")
        f.write("         RECU D'ENVOI DE TRANSFERT\n")
        f.write("=" * 52 + "\n")
        f.write(f"  Code d'envoi      : {transfert['code_envoi']}\n")
        f.write(f"  Date              : {transfert.get('date_transfert', datetime.now())}\n")
        f.write(f"  Type              : {transfert.get('type_transfert', '')}\n")
        f.write("-" * 52 + "\n")
        f.write(f"  Expéditeur        : {transfert.get('expediteur', '')}\n")
        f.write(f"  Tél. Expéditeur   : {transfert.get('tel_expediteur', '')}\n")
        f.write("-" * 52 + "\n")
        f.write(f"  Destinataire      : {transfert.get('destinataire', '')}\n")
        f.write(f"  Tél. Destinataire : {transfert.get('tel_destinataire', '')}\n")
        f.write(f"  Pays              : {transfert.get('pays', '')}\n")
        f.write(f"  Ville             : {transfert.get('ville', '')}\n")
        f.write("-" * 52 + "\n")
        f.write(f"  Montant envoyé    : {transfert.get('montant', 0):,.0f} FCFA\n")
        f.write(f"  Frais             : {transfert.get('frais', 0):,.0f} FCFA\n")
        f.write("=" * 52 + "\n")
        f.write("  Signature de l'agent : _________________\n")
    return filename


def generer_recu_retrait(transfert: dict) -> str:
    folder = _ensure_dir("retrait")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = os.path.join(folder, f"retrait_{transfert['code_envoi']}_{timestamp}.txt")
    with open(filename, "w", encoding="utf-8") as f:
        f.write("=" * 52 + "\n")
        f.write("       RECU DE RETRAIT DE TRANSFERT\n")
        f.write("=" * 52 + "\n")
        f.write(f"  Code d'envoi      : {transfert['code_envoi']}\n")
        f.write(f"  Date de retrait   : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("-" * 52 + "\n")
        f.write(f"  Expéditeur        : {transfert.get('expediteur', '')}\n")
        f.write(f"  Destinataire      : {transfert.get('destinataire', '')}\n")
        f.write(f"  Tél. Destinataire : {transfert.get('tel_destinataire', '')}\n")
        f.write("-" * 52 + "\n")
        f.write(f"  Montant reçu      : {transfert.get('montant', 0):,.0f} FCFA\n")
        f.write(f"  Statut            : Payé\n")
        f.write("=" * 52 + "\n")
        f.write("  Signature du bénéficiaire : _________________\n")
    return filename
