import unittest

from painel.core.entidades import Aluno, Nota
from painel.core.metricas import ranking_por_disciplina


class MetricasTestCase(unittest.TestCase):
    def test_ranking_traz_os_3_melhores_da_disciplina(self):
        alunos = [
            Aluno(1, "Ana", "3A"),
            Aluno(2, "Bruno", "3A"),
            Aluno(3, "Carla", "3B"),
            Aluno(4, "Davi", "3B"),
        ]
        notas = [
            Nota(1, "Matemática", "P1", 9.0),
            Nota(2, "Matemática", "P1", 7.0),
            Nota(3, "Matemática", "P1", 8.0),
            Nota(4, "Matemática", "P1", 5.0),
        ]

        ranking = ranking_por_disciplina(alunos, notas)

        self.assertEqual(
            ranking["Matemática"],
            (("Ana", 9.0), ("Carla", 8.0), ("Bruno", 7.0)),
        )

    def test_ranking_usa_a_media_do_aluno_na_disciplina(self):
        alunos = [Aluno(1, "Ana", "3A")]
        notas = [Nota(1, "Física", "P1", 8.0), Nota(1, "Física", "P2", 6.0)]

        ranking = ranking_por_disciplina(alunos, notas)

        self.assertEqual(ranking["Física"], (("Ana", 7.0),))


if __name__ == "__main__":
    unittest.main()