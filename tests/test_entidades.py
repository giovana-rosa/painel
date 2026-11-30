import unittest

from painel.core.entidades import Aluno, Nota


class EntidadesTestCase(unittest.TestCase):
    def test_aluno_exibe_identificacao_derivada(self):
        aluno = Aluno(1001, "Ana Souza", "3A")

        self.assertEqual(aluno.identificacao, "#1001 Ana Souza")

    def test_aluno_calcula_media_aritmetica(self):
        aluno = Aluno(1001, "Ana Souza", "3A", (8.5, 7.0))

        self.assertEqual(aluno.media(), 7.75)

    def test_aluno_sem_notas_nao_tem_media(self):
        aluno = Aluno(1001, "Ana Souza", "3A")

        self.assertIsNone(aluno.media())
        self.assertEqual(aluno.situacao(6.0, 4.0), "sem notas")

    def test_situacao_respeita_os_limites(self):
        self.assertEqual(Aluno(1, "A", "3A", (6.0,)).situacao(6.0, 4.0), "aprovado")
        self.assertEqual(Aluno(2, "B", "3A", (5.9,)).situacao(6.0, 4.0), "recuperação")
        self.assertEqual(Aluno(3, "C", "3A", (4.0,)).situacao(6.0, 4.0), "recuperação")
        self.assertEqual(Aluno(4, "D", "3A", (3.9,)).situacao(6.0, 4.0), "reprovado")

    def test_nota_expoe_chave_unica(self):
        nota = Nota(1001, "Matemática", "P1", 8.5)

        self.assertEqual(nota.chave, (1001, "Matemática", "P1"))

    def test_entidades_sao_imutaveis(self):
        aluno = Aluno(1001, "Ana Souza", "3A")

        with self.assertRaises(AttributeError):
            aluno.nome = "Outro nome"


if __name__ == "__main__":
    unittest.main()