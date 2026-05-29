from pathlib import Path
import json
import subprocess
import sys


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def main():
    casos = json.loads((DATA_DIR / "casos_teste.json").read_text(encoding="utf-8"))

    print("Casos de teste documentados")
    print("-" * 40)

    for indice, caso in enumerate(casos, start=1):
        print(f"{indice}. Pergunta: {caso['pergunta']}")
        print(f"   Esperado: {caso['esperado']}")
        print()

    print("Use a aba Avaliação do app Streamlit para ver as respostas atuais do agente.")


if __name__ == "__main__":
    main()
