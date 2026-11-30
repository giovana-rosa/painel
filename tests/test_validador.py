import unittest

from painel.core.entidades import LinhaBruta
from painel.core.validador import separar_registros, validar_aluno, validar_nota

CONFIG = {"nota_maxima": 10.0}


def linha_nota(matricula="1001", disciplina="Matemática", avaliacao="P1", nota="8.0"):
    return LinhaBruta(
        2,
        {
            "matricula": matricula,
            "disciplina": disciplina,
            "avaliacao": avaliacao,
            "nota": nota,
        },
    )


class ValidadorTestCase(unittest.TestCase):
    def test_aluno_valido_nao_tem_erro(self):
        linha = LinhaBruta(2, {"matricula": "1001", "nome": "Ana", "turma": "3A"})

        self.assertIsNone(validar_aluno(linha, set()))

    def test_aluno_com_campo_vazio(self):
        linha = LinhaBruta(2, {"matricula": "1001", "nome": "", "turma": "3A"})

        self.assertEqual(validar_aluno(linha, set()), "campo vazio")

    def test_aluno_com_matricula_invalida(self):
        linha = LinhaBruta(2, {"matricula": "10x7", "nome": "Ana", "turma": "3A"})

        self.assertIn("matrícula inválida", validar_aluno(linha, set()))

    def test_aluno_com_matricula_duplicada(self):
        linha = LinhaBruta(2, {"matricula": "1001", "nome": "Ana", "turma": "3A"})

        self.assertIn("já cadastrada", validar_aluno(linha, {"1001"}))

    def test_nota_valida_nao_tem_erro(self):
        self.assertIsNone(validar_nota(linha_nota(), set(), {"1001"}, CONFIG))

    def test_nota_que_nao_e_numero(self):
        erro = validar_nota(linha_nota(nota="oito"), set(), {"1001"}, CONFIG)

        self.assertIn("nota inválida", erro)

    def test_nota_fora_do_intervalo(self):
        acima = validar_nota(linha_nota(nota="12"), set(), {"1001"}, CONFIG)
        abaixo = validar_nota(linha_nota(nota="-1"), set(), {"1001"}, CONFIG)

        self.assertIn("fora do intervalo", acima)
        self.assertIn("fora do intervalo", abaixo)

    def test_nota_com_matricula_inexistente(self):
        erro = validar_nota(linha_nota(matricula="9999"), set(), {"1001"}, CONFIG)

        self.assertIn("matrícula inexistente", erro)

    def test_nota_duplicada(self):
        vistos = {("1001", "Matemática", "P1")}

        erro = validar_nota(linha_nota(), vistos, {"1001"}, CONFIG)

        self.assertIn("avaliação duplicada", erro)

    def test_reporta_o_primeiro_erro_da_ordem(self):
        linha = linha_nota(matricula="9999", nota="oito")

        erro = validar_nota(linha, set(), {"1001"}, CONFIG)

        self.assertIn("nota inválida", erro)

    def test_separar_registros_acumula_erros_sem_interromper(self):
        linhas = [
            LinhaBruta(2, {"matricula": "1001", "nome": "Ana", "turma": "3A"}),
            LinhaBruta(3, {"matricula": "", "nome": "Bruno", "turma": "3A"}),
            LinhaBruta(4, {"matricula": "1001", "nome": "Repetida", "turma": "3A"}),
            LinhaBruta(5, {"matricula": "1002", "nome": "Carla", "turma": "3B"}),
        ]

        validos, invalidos = separar_registros(
            "alunos.csv", linhas, validar_aluno, lambda linha: linha.dados["matricula"]
        )

        self.assertEqual([linha.linha for linha in validos], [2, 5])
        self.assertEqual([erro.linha for erro in invalidos], [3, 4])
        self.assertEqual(invalidos[0].identificacao, "alunos.csv:3")


if __name__ == "__main__":
    unittest.main()