import argparse
import logging
from pathlib import Path

from .infra.relatorios import criar_gerador
from .services.processamento import executar_processamento


def configurar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Painel de notas da turma.")
    parser.add_argument("--alunos", help="Caminho do CSV de alunos.", default="data/alunos.csv")
    parser.add_argument("--notas", help="Caminho do CSV de notas.", default="data/notas.csv")
    parser.add_argument("--config", help="Caminho do JSON de configuração.", default="data/config.json")
    parser.add_argument("--formato", choices=("texto", "json"), default="texto")
    parser.add_argument("--output", type=Path, default=Path("output"))
    return parser


def main(argv: list[str] | None = None) -> int:
    args = configurar_parser().parse_args(argv)
    args.output.mkdir(parents=True, exist_ok=True)
    log_path = args.output / "painel.log"
    logging.basicConfig(
        filename=log_path,
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )
    logging.info("Iniciando processamento")
    try:
        resultado = executar_processamento(args.alunos, args.notas, args.config)
        relatorio = criar_gerador(args.formato).render(resultado)
        nome = "relatorio.txt" if args.formato == "texto" else f"relatorio.{args.formato}"
        (args.output / nome).write_text(relatorio, encoding="utf-8")
        logging.info(
            "Processamento concluído: %d alunos, %d notas válidas, %d erros",
            len(resultado.alunos),
            len(resultado.notas),
            len(resultado.erros),
        )
        print(relatorio, end="")
        return 0
    except (OSError, ValueError, KeyError) as erro:
        logging.exception("Falha no processamento")
        print(f"[ERRO] {erro}")
        return 1