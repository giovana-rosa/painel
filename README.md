# Painel de Notas da Turma

Projeto final de Fundamentos de Python. Lê os arquivos de alunos e notas de uma turma, valida os registros, calcula médias e situação de cada aluno e gera relatórios em texto e JSON, incluindo a lista de erros encontrados.

## Executar

Na pasta raiz do projeto:

```bash
python -m painel \
  --alunos data/alunos.csv \
  --notas data/notas.csv \
  --config data/config.json \
  --formato json \
  --output output/
```

No Windows (PowerShell ou Git Bash), use tudo em uma linha:

```bash
python -m painel --alunos data/alunos.csv --notas data/notas.csv --config data/config.json --formato json --output output/
```

Opções:

| Opção | Descrição | Padrão |
|---|---|---|
| `--alunos` | CSV de alunos | `data/alunos.csv` |
| `--notas` | CSV de notas | `data/notas.csv` |
| `--config` | JSON de configuração | `data/config.json` |
| `--formato` | `texto` ou `json` | `texto` |
| `--output` | Pasta de saída (criada se não existir) | `output/` |

Arquivos gerados em `output/`:

- `relatorio.txt` ou `relatorio.json`, conforme o formato
- `painel.log`, com o registro da execução

## Testar

```bash
python -m unittest discover -s tests -v
```

Os testes não dependem dos arquivos de `data/`: eles criam seus próprios dados temporários.

## Extensão opcional

O relatório inclui o ranking dos 3 melhores alunos por disciplina (média do aluno em cada disciplina). No texto aparece na seção "Top 3 por disciplina"; no JSON, na chave `ranking`.

## Estrutura

```
painel/
    painel/
        __main__.py        # permite python -m painel
        main.py            # CLI: argparse e logging
        core/              # regra de negócio
            entidades.py
            validador.py
            transformador.py
            metricas.py
            resultados.py
        infra/             # leitura e escrita de arquivos
            arquivos.py
            relatorios.py
        services/
            processamento.py   # orquestra o fluxo
    data/
    tests/
    README.md
```

A regra de negócio fica no `core/` (sem `csv`, `json` ou `argparse`). A leitura de arquivos e os relatórios ficam na `infra/`. A CLI só recebe os argumentos e chama o service.

## Regras de validação

Cada linha rejeitada gera um erro, e só o primeiro problema encontrado é registrado, nesta ordem: campo vazio, formato, intervalo, matrícula. Em caso de duplicata, vale o primeiro registro. A numeração de linha conta o cabeçalho como linha 1. Espaços sobrando nas pontas dos campos são removidos.

Média do aluno e média da disciplina são médias aritméticas das notas válidas. A situação usa a média sem arredondar:

- média ≥ `media_aprovacao`: aprovado
- média ≥ `media_recuperacao`: recuperação
- caso contrário: reprovado