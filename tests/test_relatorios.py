import json
import unittest

from painel.core.entidades import Aluno, Nota
from painel.core.resultados import RegistroInvalido, ResultadoProcessamento
from painel.infra.relatorios import (
    GeradorRelatorio,
    RelatorioJson,
    RelatorioTexto,
    criar_gerador,
)


def resultado_exemplo():
    return ResultadoProcessamento(
        alunos=(Aluno(1001, "Ana Souza", "3A", (8.5, 7.0)),),
        notas=(
            Nota(1001, "Matemática", "P1", 8.5),
            Nota(1001, "Matemática", "P2", 7.0),
        ),
        alunos_invalidos=(),
        notas_invalidas=(
            RegistroInvalido("notas.csv", 3, {}, "matrícula inexistente (1033)"),
        ),
        medias_disciplinas={"Matemática": 7.75},
        media_aprovacao=6.0,
        media_recuperacao=4.0,
    )


class RelatoriosTestCase(unittest.TestCase):
    def test_gerador_relatorio_e_uma_abc(self):
        self.assertTrue(issubclass(RelatorioTexto, GeradorRelatorio))
        self.assertTrue(issubclass(RelatorioJson, GeradorRelatorio))

        with self.assertRaises(TypeError):
            GeradorRelatorio()

        class GeradorIncompleto(GeradorRelatorio):
            pass

        with self.assertRaises(TypeError):
            GeradorIncompleto()

    def test_relatorio_texto_exibe_resumo_alunos_e_erros(self):
        texto = RelatorioTexto().render(resultado_exemplo())

        self.assertIn("Alunos processados: 1", texto)
        self.assertIn("média 7.75", texto)
        self.assertIn("aprovado", texto)
        self.assertIn("Erros encontrados (1)", texto)
        self.assertIn("notas.csv:3", texto)

    def test_relatorio_json_preserva_dados_do_resultado(self):
        documento = json.loads(RelatorioJson().render(resultado_exemplo()))

        self.assertEqual(documento["resumo"]["total_erros"], 1)
        self.assertEqual(documento["alunos"][0]["nome"], "Ana Souza")
        self.assertEqual(documento["alunos"][0]["media"], 7.75)
        self.assertEqual(documento["alunos"][0]["situacao"], "aprovado")
        self.assertEqual(documento["erros"][0]["linha"], 3)

    def test_criar_gerador_escolhe_a_classe_pelo_formato(self):
        self.assertIsInstance(criar_gerador("texto"), RelatorioTexto)
        self.assertIsInstance(criar_gerador("json"), RelatorioJson)


if __name__ == "__main__":
    unittest.main()