from pathlib import Path

from ..core.metricas import medias_por_disciplina, ranking_por_disciplina
from ..core.resultados import ResultadoProcessamento
from ..core.transformador import transformar_alunos, transformar_notas
from ..core.validador import separar_registros, validar_aluno, validar_nota
from ..infra.arquivos import carregar_alunos, carregar_config, carregar_notas


def executar_processamento(
    caminho_alunos: str | Path,
    caminho_notas: str | Path,
    caminho_config: str | Path,
) -> ResultadoProcessamento:
    alunos_raw = carregar_alunos(caminho_alunos)
    notas_raw = carregar_notas(caminho_notas)
    config = carregar_config(caminho_config)

    alunos_validos, alunos_invalidos = separar_registros(
        "alunos.csv",
        alunos_raw,
        validar_aluno,
        lambda linha: linha.dados["matricula"],
    )
    matriculas = {linha.dados["matricula"] for linha in alunos_validos}
    notas_validas, notas_invalidas = separar_registros(
        "notas.csv",
        notas_raw,
        validar_nota,
        lambda linha: (
            linha.dados["matricula"],
            linha.dados["disciplina"],
            linha.dados["avaliacao"],
        ),
        matriculas_alunos=matriculas,
        config=config,
    )

    notas = transformar_notas(notas_validas)
    alunos = transformar_alunos(alunos_validos, notas)
    return ResultadoProcessamento(
        alunos=tuple(alunos),
        notas=tuple(notas),
        alunos_invalidos=tuple(alunos_invalidos),
        notas_invalidas=tuple(notas_invalidas),
        medias_disciplinas=medias_por_disciplina(notas),
        media_aprovacao=config["media_aprovacao"],
        media_recuperacao=config["media_recuperacao"],
        ranking=ranking_por_disciplina(alunos, notas),
    )