from abc import ABC, abstractmethod
import json

from ..core.resultados import ResultadoProcessamento


class GeradorRelatorio(ABC):
    @abstractmethod
    def render(self, resultado: ResultadoProcessamento) -> str: ...


class RelatorioTexto(GeradorRelatorio):
    def render(self, resultado: ResultadoProcessamento) -> str:
        linhas = [
            "PAINEL DE NOTAS — RESUMO",
            f"Alunos processados: {len(resultado.alunos)}",
            f"Registros de nota válidos: {len(resultado.notas)} "
            f"| inválidos: {len(resultado.notas_invalidas)}",
            "",
            "Situação dos alunos",
        ]
        for aluno in resultado.alunos:
            media = aluno.media()
            texto_media = "-" if media is None else f"{media:.2f}"
            linhas.append(
                f"  {aluno.nome:<22} {aluno.turma}  média {texto_media}  "
                f"{resultado.situacao(aluno)}"
            )

        linhas += ["", "Média por disciplina"]
        for disciplina, media in resultado.medias_disciplinas.items():
            linhas.append(f"  {disciplina:<12} {media:.2f}")
        linhas += ["", "Top 3 por disciplina"]
        for disciplina, itens in resultado.ranking.items():
            linhas.append(f"  {disciplina}")
            for posicao, (nome, media) in enumerate(itens, start=1):
                linhas.append(f"    {posicao}. {nome:<22} {media:.2f}")
        linhas += ["", f"Erros encontrados ({len(resultado.erros)})"]
        for erro in resultado.erros:
            linhas.append(f"  {erro.identificacao}  {erro.erro}")

        return "\n".join(linhas) + "\n"


class RelatorioJson(GeradorRelatorio):
    def render(self, resultado: ResultadoProcessamento) -> str:
        return json.dumps(resultado.to_dict(), ensure_ascii=False, indent=2) + "\n"


def criar_gerador(formato: str) -> GeradorRelatorio:
    geradores = {
        "texto": RelatorioTexto,
        "json": RelatorioJson,
    }
    return geradores[formato]()
