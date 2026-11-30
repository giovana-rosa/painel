from .entidades import Aluno, Nota


def medias_por_disciplina(notas: list[Nota]) -> dict[str, float]:
    por_disciplina: dict[str, list[float]] = {}
    for nota in notas:
        por_disciplina.setdefault(nota.disciplina, []).append(nota.valor)
    return {
        disciplina: sum(valores) / len(valores)
        for disciplina, valores in sorted(por_disciplina.items())
    }

def ranking_por_disciplina(
    alunos: list[Aluno],
    notas: list[Nota],
    limite: int = 3,
) -> dict[str, tuple[tuple[str, float], ...]]:
    nomes = {aluno.matricula: aluno.nome for aluno in alunos}
    valores: dict[str, dict[int, list[float]]] = {}
    for nota in notas:
        valores.setdefault(nota.disciplina, {}).setdefault(nota.matricula, []).append(nota.valor)

    ranking = {}
    for disciplina, por_aluno in sorted(valores.items()):
        medias = [
            (nomes[matricula], sum(lista) / len(lista))
            for matricula, lista in por_aluno.items()
        ]
        medias.sort(key=lambda item: (-item[1], item[0]))
        ranking[disciplina] = tuple(medias[:limite])
    return ranking