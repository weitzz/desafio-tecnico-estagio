#!/usr/bin/env python3
"""Classifica propostas de materiais conforme as regras do desafio técnico."""

import json
from pathlib import Path

LIMITE_CUSTO = 3000
LIMITE_PRAZO = 5
ARQUIVO_DADOS = Path(__file__).with_name("propostas.json")


def carregar_propostas(caminho=ARQUIVO_DADOS):
    """Carrega a lista de propostas de um arquivo JSON."""
    with open(caminho, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)

    if not isinstance(dados, list):
        raise ValueError("O JSON deve conter uma lista de propostas.")

    return dados


def avaliar_proposta(proposta):
    """Retorna (aprovada, motivos); ausência de dado impede classificação."""
    campos_obrigatorios = ("custo_reais", "prazo_dias_uteis", "pessoas")
    ausentes = [campo for campo in campos_obrigatorios if proposta.get(campo) is None]

    if ausentes:
        nomes = {
            "custo_reais": "custo total",
            "prazo_dias_uteis": "prazo de entrega",
            "pessoas": "quantidade de pessoas atendidas",
        }
        motivos = [f"dado não informado: {nomes[campo]}" for campo in ausentes]
        return False, motivos

    motivos = []
    if proposta["custo_reais"] > LIMITE_CUSTO:
        motivos.append(
            f"custo de R$ {proposta['custo_reais']:,.2f} ultrapassa o limite de "
            f"R$ {LIMITE_CUSTO:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        )
    if proposta["prazo_dias_uteis"] > LIMITE_PRAZO:
        motivos.append(
            f"prazo de {proposta['prazo_dias_uteis']} dias úteis ultrapassa o limite "
            f"de {LIMITE_PRAZO} dias úteis"
        )

    return len(motivos) == 0, motivos


def classificar_propostas(propostas):
    """Separa aprovadas e reprovadas e ordena as aprovadas pelos critérios."""
    aprovadas = []
    reprovadas = []

    for proposta in propostas:
        aprovada, motivos = avaliar_proposta(proposta)
        if aprovada:
            aprovadas.append(proposta)
        else:
            reprovadas.append((proposta, motivos))

    aprovadas.sort(
        key=lambda proposta: (
            -proposta["pessoas"],
            proposta["custo_reais"],
            proposta["id"],
        )
    )
    return aprovadas, reprovadas


def formatar_reais(valor):
    """Formata um valor numérico no padrão brasileiro."""
    texto = f"{valor:,.2f}"
    texto = texto.replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"


def exibir_resultado(aprovadas, reprovadas):
    print("PROPOSTAS APROVADAS (ordem de classificação)")
    if not aprovadas:
        print("Nenhuma proposta aprovada.")
    for posicao, proposta in enumerate(aprovadas, start=1):
        print(
            f"{posicao}º - {proposta['id']}: "
            f"{formatar_reais(proposta['custo_reais'])}; "
            f"{proposta['prazo_dias_uteis']} dias úteis; "
            f"{proposta['pessoas']} pessoas."
        )

    print("\nPROPOSTAS FORA DA CLASSIFICAÇÃO")
    if not reprovadas:
        print("Nenhuma proposta fora da classificação.")
    for proposta, motivos in reprovadas:
        print(f"{proposta['id']}: " + "; ".join(motivos) + ".")


def main():
    propostas = carregar_propostas()
    aprovadas, reprovadas = classificar_propostas(propostas)
    exibir_resultado(aprovadas, reprovadas)


if __name__ == "__main__":
    main()
