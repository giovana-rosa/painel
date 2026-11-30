from dataclasses import dataclass


@dataclass(frozen=True)
class LinhaBruta:
    linha: int
    dados: dict[str, str]


@dataclass(frozen=True)
class Aluno:
    matricula: int
    nome: str
    turma: str
    notas: tuple[float, ...] = ()

    @property
    def identificacao(self) -> str:
        return f"#{self.matricula} {self.nome}"

    def media(self) -> float | None:
        if not self.notas:
            return None
        return sum(self.notas) / len(self.notas)

    def situacao(self, media_aprovacao: float, media_recuperacao: float) -> str:
        media = self.media()
        if media is None:
            return "sem notas"
        if media >= media_aprovacao:
            return "aprovado"
        if media >= media_recuperacao:
            return "recuperação"
        return "reprovado"


@dataclass(frozen=True)
class Nota:
    matricula: int
    disciplina: str
    avaliacao: str
    valor: float

    @property
    def chave(self) -> tuple[int, str, str]:
        return (self.matricula, self.disciplina, self.avaliacao)