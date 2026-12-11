# 26 · Sistema de combate a incêndio

[Índice da documentação](README.md) · [Baixar a skill](../skills/26-combate-incendio.zip)

**Grupo:** Segurança e infraestrutura

**O equipamento:** Extintores, detecção, alarme e iluminação de emergência. **Por que manter:** Mantém a resposta a incêndio pronta e dentro da validade.

## O que a skill faz

Gera quatro documentos Word (.docx) para sistema de combate a incêndio: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de sistema de combate a incêndio para a Usina Exemplo, documento DOC-001."*

## Entradas

| Entrada | Parâmetro | Se não informar |
|---|---|---|
| Nome da instalação | `--instalacao` | Usina Exemplo |
| Número do documento | `--numero` | PREENCHER |
| Tipo de documento | `--tipo` (`inspecao`, `preventiva`, `preditiva`, `plano`, `todos`) | todos |
| Pasta de saída | `--saida` | saida |

## Saídas

| Arquivo | Conteúdo |
|---|---|
| `combate-incendio-inspecao.docx` | Ficha de inspeção visual |
| `combate-incendio-preventiva.docx` | Ficha de manutenção preventiva |
| `combate-incendio-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `combate-incendio-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Verificar manômetros dos extintores
2. Conferir lacres
3. Observar sinalização
4. Checar acessos desobstruídos

### Manutenção preventiva · periodicidade sugerida: anual

1. Recarregar extintores vencidos
2. Limpar detectores
3. Testar acionadores

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Ensaiar hidrostaticamente conforme norma
2. Testar central de alarme
3. Medir autonomia da iluminação

## Como executar

Descompacte `26-combate-incendio.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
