import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ALUNOS = "matricula,nome,turma\n1001,Ana Souza,3A\n"
NOTAS = "matricula,disciplina,avaliacao,nota\n1001,Matemática,P1,8.0\n1001,Matemática,P2,abc\n"
CONFIG = {"media_aprovacao": 6.0, "media_recuperacao": 4.0, "nota_maxima": 10.0}


class CliTestCase(unittest.TestCase):
    def rodar(self, base, saida, alunos="alunos.csv"):
        projeto = Path(__file__).resolve().parents[1]
        return subprocess.run(
            [
                sys.executable,
                "-m",
                "painel",
                "--alunos",
                str(base / alunos),
                "--notas",
                str(base / "notas.csv"),
                "--config",
                str(base / "config.json"),
                "--formato",
                "json",
                "--output",
                str(saida),
            ],
            cwd=projeto,
            capture_output=True,
            text=True,
        )

    def criar_entradas(self, base):
        (base / "alunos.csv").write_text(ALUNOS, encoding="utf-8")
        (base / "notas.csv").write_text(NOTAS, encoding="utf-8")
        (base / "config.json").write_text(json.dumps(CONFIG), encoding="utf-8")

    def test_cli_salva_relatorio_json_e_log(self):
        with tempfile.TemporaryDirectory() as pasta:
            base = Path(pasta)
            self.criar_entradas(base)
            saida = base / "saida"

            processo = self.rodar(base, saida)

            self.assertEqual(processo.returncode, 0, processo.stderr)
            relatorio = json.loads((saida / "relatorio.json").read_text(encoding="utf-8"))
            self.assertEqual(relatorio["resumo"]["alunos_processados"], 1)
            self.assertEqual(relatorio["resumo"]["total_erros"], 1)
            self.assertTrue((saida / "painel.log").exists())

    def test_cli_falha_com_arquivo_inexistente(self):
        with tempfile.TemporaryDirectory() as pasta:
            base = Path(pasta)
            self.criar_entradas(base)

            processo = self.rodar(base, base / "saida", alunos="nao_existe.csv")

            self.assertEqual(processo.returncode, 1)
            self.assertIn("[ERRO]", processo.stdout)


if __name__ == "__main__":
    unittest.main()