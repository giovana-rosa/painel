from collections.abc import Callable, Iterable
from typing import Any

from .entidades import LinhaBruta
from .resultados import RegistroInvalido


def numero_inteiro(texto: str) -> bool:
    return texto.isdigit()


def numero_decimal(texto: str) -> bool:
    try:
        float(texto)
    except ValueError:
        return False
    return True


def validar_aluno(linha: LinhaBruta, vistos: set[str]) -> str | None:
    dados = linha.dados
    if not dados.get("matricula") or not dados.get("nome") or not dados.get("turma"):
        return "campo vazio"
    if not numero_inteiro(dados["matricula"]):
        return f"matrícula inválida ('{dados['matricula']}')"
    if dados["matricula"] in vistos:
        return f"matrícula {dados['matricula']} já cadastrada"
    return None


def validar_nota(
    linha: LinhaBruta,
    vistos: set[tuple[str, str, str]],
    matriculas_alunos: set[str],
    config: dict[str, Any],
) -> str | None:
    dados = linha.dados
    campos = ("matricula", "disciplina", "avaliacao", "nota")
    if any(not dados.get(campo) for campo in campos):
        return "campo vazio"
    if not numero_decimal(dados["nota"]):
        return f"nota inválida ('{dados['nota']}')"
    valor = float(dados["nota"])
    if valor < 0 or valor > config.get("nota_maxima", 10.0):
        return f"nota fora do intervalo ({valor})"
    if dados["matricula"] not in matriculas_alunos:
        return f"matrícula inexistente ({dados['matricula']})"
    chave = (dados["matricula"], dados["disciplina"], dados["avaliacao"])
    if chave in vistos:
        return f"avaliação duplicada ({dados['disciplina']} {dados['avaliacao']})"
    return None


def separar_registros(
    arquivo: str,
    linhas: Iterable[LinhaBruta],
    funcao_validar: Callable[..., str | None],
    funcao_chave: Callable[[LinhaBruta], Any],
    **kwargs: Any,
) -> tuple[list[LinhaBruta], list[RegistroInvalido]]:
    validos = []
    invalidos = []
    vistos: set[Any] = set()
    for linha in linhas:
        erro = funcao_validar(linha, vistos=vistos, **kwargs)
        if erro:
            invalidos.append(RegistroInvalido(arquivo, linha.linha, linha.dados, erro))
        else:
            vistos.add(funcao_chave(linha))
            validos.append(linha)
    return validos, invalidos