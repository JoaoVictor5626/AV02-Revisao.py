def bolsa(valor_recebido: float) -> float:
    if valor_recebido > 150.99:
        return "Ação está cara! Compre com cuidado."
    else:
        return "Ação está barata!"