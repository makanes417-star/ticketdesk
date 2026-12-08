def creer_ticket(titre):
    if not titre or not titre.strip():
        raise ValueError("Le titre est obligatoire")
    return {"titre": titre.strip(), "statut": "ouvert"}


def fermer_ticket(ticket):
    return {**ticket, "statut": "ferme"}
