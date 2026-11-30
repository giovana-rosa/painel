from .entidades import Aluno, LinhaBruta, Nota


def transformar_notas(linhas: list[LinhaBruta]) -> list[Nota]:
    return [
        Nota(
            matricula=int(linha.dados["matricula"]),
            disciplina=linha.dados["disciplina"],
            avaliacao=linha.dados["avaliacao"],
            valor=float(linha.dados["nota"]),
        )
        for linha in linhas
    ]


def transformar_alunos(linhas: list[LinhaBruta], notas: list[Nota]) -> list[Aluno]:
    return [
        Aluno(
            matricula=int(linha.dados["matricula"]),
            nome=linha.dados["nome"],
            turma=linha.dados["turma"],
            notas=tuple(
                nota.valor
                for nota in notas
                if nota.matricula == int(linha.dados["matricula"])
            ),
        )
        for linha in linhas
    ]