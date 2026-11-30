import json
import tempfile
import unittest
from pathlib import Path

from painel.services.processamento import executar_processamento

ALUNOS = """matricula,nome,turma
1001,Ana Souza,3A
1002, Bruno Lima ,3B
1001,Repetida,3A
"""

NOTAS = """matricula,disciplina,avaliacao,nota
1001,Matemática,P1,8.0
1001,Matemática,P2,6.0
1002,Matemática,P1,3.0
1002,Matemática,P1,9.0
1099,Matemática,P1,5.0
1001,Física,P1,oito
"""

CONFIG = {"media_aprovacao": 6.0, "media_recuperacao": 4.0, "nota_maxima": 10.0}


class ProcessamentoTestCase(unittest.TestCase):
    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.addCleanup(self.pasta.cleanup)
        base = Path(self.pasta.name)
        (base / "alunos.csv").write_text(ALUNOS, encoding="utf-8")
        (base / "notas.csv").write_text(NOTAS, encoding="utf-8")
        (base / "config.json").write_text(json.dumps(CONFIG), encoding="utf-8")
        self.base = base

    def processar(self):
        return executar_processamento(
            self.base / "alunos.csv",
            self.base / "notas.csv",
            self.base / "config.json",
        )

    def test_separa_validos_e_invalidos(self):
        resultado = self.processar()

        self.assertEqual(len(resultado.alunos), 2)
        self.assertEqual(len(resultado.alunos_invalidos), 1)
        self.assertEqual(len(resultado.notas), 3)
        self.assertEqual(len(resultado.notas_invalidas), 3)
        self.assertEqual(len(resultado.erros), 4)

    def test_registra_arquivo_e_linha_dos_erros(self):
        resultado = self.processar()

        identificacoes = [erro.identificacao for erro in resultado.erros]

        self.assertEqual(
            identificacoes,
            ["alunos.csv:4", "notas.csv:5", "notas.csv:6", "notas.csv:7"],
        )

    def test_limpa_espacos_sobrando(self):
        resultado = self.processar()

        nomes = [aluno.nome for aluno in resultado.alunos]

        self.assertIn("Bruno Lima", nomes)

    def test_calcula_medias_e_situacao(self):
        resultado = self.processar()
        ana, bruno = resultado.alunos

        self.assertEqual(ana.media(), 7.0)
        self.assertEqual(resultado.situacao(ana), "aprovado")
        self.assertEqual(bruno.media(), 3.0)
        self.assertEqual(resultado.situacao(bruno), "reprovado")
        self.assertAlmostEqual(resultado.medias_disciplinas["Matemática"], 17 / 3)


if __name__ == "__main__":
    unittest.main()