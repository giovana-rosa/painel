from dataclasses import dataclass, field
from typing import Any

from .entidades import Aluno, Nota


@dataclass(frozen=True)
class RegistroInvalido:
    arquivo: str
    linha: int
    registro: dict[str, str]
    erro: str

    @property
    def identificacao(self) -> str:
        return f"{self.arquivo}:{self.linha}"


@dataclass(frozen=True)
class ResultadoProcessamento:
    alunos: tuple[Aluno, ...]
    notas: tuple[Nota, ...]
    alunos_invalidos: tuple[RegistroInvalido, ...]
    notas_invalidas: tuple[RegistroInvalido, ...]
    medias_disciplinas: dict[str, float]
    media_aprovacao: float
    media_recuperacao: float
    ranking: dict[str, tuple[tuple[str, float], ...]] = field(default_factory=dict)

    @property
    def erros(self) -> tuple[RegistroInvalido, ...]:
        return (*self.alunos_invalidos, *self.notas_invalidas)

    def situacao(self, aluno: Aluno) -> str:
        return aluno.situacao(self.media_aprovacao, self.media_recuperacao)

    def to_dict(self) -> dict[str, Any]:
        return {
            "resumo": {
                "alunos_processados": len(self.alunos),
                "notas_validas": len(self.notas),
                "notas_invalidas": len(self.notas_invalidas),
                "total_erros": len(self.erros),
            },
            "alunos": [
                {
                    "matricula": aluno.matricula,
                    "nome": aluno.nome,
                    "turma": aluno.turma,
                    "media": None if aluno.media() is None else round(aluno.media(), 2),
                    "situacao": self.situacao(aluno),
                }
                for aluno in self.alunos
            ],
            "medias_disciplinas": {
                disciplina: round(media, 2)
                for disciplina, media in self.medias_disciplinas.items()
            },
            "ranking": {
                disciplina: [
                    {"nome": nome, "media": round(media, 2)} for nome, media in itens
                ]
                for disciplina, itens in self.ranking.items()
            },
            "erros": [
                {"arquivo": item.arquivo, "linha": item.linha, "erro": item.erro}
                for item in self.erros
            ],
        }
