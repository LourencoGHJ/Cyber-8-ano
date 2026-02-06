#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simulador educativo anti-phishing (8.º ano).
Este programa é apenas para aprendizagem e NÃO realiza ataques reais.
"""

from textwrap import dedent


INTRO = dedent(
    """
    ==========================================
      CyberGuard Júnior — Simulador Anti‑Phishing
    ==========================================
    Objetivo: aprender a reconhecer links duvidosos e proteger dados.
    """
).strip()


MENSAGENS = [
    {
        "canal": "SMS",
        "texto": "Encomenda presa. Clica aqui para confirmar: entrega-rapida.net/pt",
        "suspeita": True,
        "motivo": (
            "Domínio estranho (não é de uma empresa conhecida) e tom urgente."
        ),
    },
    {
        "canal": "Email",
        "texto": "Detectámos login suspeito. Verifica já a tua conta: seguranca-conta.com",
        "suspeita": True,
        "motivo": "Link genérico e sem referência a um serviço real.",
    },
    {
        "canal": "Rede Social",
        "texto": "Vê quem andou a ver o teu perfil! Link: perfil-vips.site",
        "suspeita": True,
        "motivo": "Promessa chamativa e domínio suspeito.",
    },
    {
        "canal": "Email",
        "texto": "Reunião de grupo às 15h. Link do documento: escola-8ano.pt/trabalhos",
        "suspeita": False,
        "motivo": "Endereço simples e relacionado com a escola.",
    },
]


SINAIS_ALERTA = [
    "Urgência: 'clica já', 'última oportunidade'.",
    "Erros ortográficos no link ou na mensagem.",
    "Domínios estranhos ou muito parecidos com os oficiais.",
    "Pedidos de dados pessoais (password, PIN, etc.).",
    "Links encurtados que escondem o destino.",
]


COMO_FUNCIONA = dedent(
    """
    ------------------------------
    Como funcionam links duvidosos
    ------------------------------
    1) O atacante cria uma mensagem que parece real.
    2) Coloca um link que imita um site conhecido.
    3) Se alguém clicar, pode ser levado a uma página falsa.
    4) A vítima pode entregar dados sem perceber.

    Nota: Isto é uma explicação de alto nível para defesa, não um guia de ataque.
    """
).strip()


COMO_IDENTIFICAR = dedent(
    """
    ------------------------------
    Como identificar links suspeitos
    ------------------------------
    - Lê o link devagar e procura letras trocadas.
    - Confirma se o domínio é mesmo o oficial.
    - Desconfia de pedidos urgentes ou assustadores.
    - Se tiveres dúvidas, pergunta a um adulto/professor.
    """
).strip()


def escolher_opcao(prompt, opcoes):
    while True:
        escolha = input(prompt).strip().lower()
        if escolha in opcoes:
            return escolha
        print("Opção inválida. Tenta novamente.")


def quiz_mensagens():
    print("\n=== Simulador de Mensagens ===")
    pontos = 0
    for idx, mensagem in enumerate(MENSAGENS, start=1):
        print(f"\nMensagem {idx} ({mensagem['canal']}):")
        print(mensagem["texto"])
        escolha = escolher_opcao("Confiar (c) ou Desconfiar (d)? ", {"c", "d"})
        acertou = (escolha == "d") == mensagem["suspeita"]
        if acertou:
            pontos += 1
            print("✅ Boa! Análise correta.")
        else:
            print("❌ Não foi a melhor escolha.")
        print(f"Explicação: {mensagem['motivo']}")
    print(f"\nPontuação final: {pontos}/{len(MENSAGENS)}")


def mostrar_sinais_alerta():
    print("\n=== Sinais de Alerta ===")
    for sinal in SINAIS_ALERTA:
        print(f"- {sinal}")


def menu():
    print(INTRO)
    while True:
        print(
            dedent(
                """
                \nEscolhe uma opção:
                1) Ver como funcionam links duvidosos
                2) Aprender a identificar links suspeitos
                3) Fazer o simulador de mensagens
                4) Ver sinais de alerta
                5) Sair
                """
            ).strip()
        )
        opcao = escolher_opcao("Opção: ", {"1", "2", "3", "4", "5"})
        if opcao == "1":
            print(f"\n{COMO_FUNCIONA}")
        elif opcao == "2":
            print(f"\n{COMO_IDENTIFICAR}")
        elif opcao == "3":
            quiz_mensagens()
        elif opcao == "4":
            mostrar_sinais_alerta()
        else:
            print("Até já! Mantém-te seguro online.")
            break


if __name__ == "__main__":
    menu()
