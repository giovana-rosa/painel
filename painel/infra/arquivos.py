import csv
import json
from pathlib import Path

from ..core.entidades import LinhaBruta


def _carregar_csv(caminho: str | Path) -> list[LinhaBruta]:
    with Path(caminho).open(encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        return [
            LinhaBruta(
                linha=numero,
                dados={
                    chave: (valor or "").strip()
                    for chave, valor in linha.items()
                    if chave
                },
            )
            for numero, linha in enumerate(leitor, start=2)
        ]


def carregar_alunos(caminho: str | Path) -> list[LinhaBruta]:
    return _carregar_csv(caminho)


def carregar_notas(caminho: str | Path) -> list[LinhaBruta]:
    return _carregar_csv(caminho)


def carregar_config(caminho: str | Path) -> dict:
    with Path(caminho).open(encoding="utf-8") as arquivo:
        return json.load(arquivo)