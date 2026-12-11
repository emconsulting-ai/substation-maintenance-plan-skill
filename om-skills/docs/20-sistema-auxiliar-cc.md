# 20 · Sistema auxiliar em corrente contínua

[Índice da documentação](README.md) · [Baixar a skill](../skills/20-sistema-auxiliar-cc.zip)

**Grupo:** Sistemas auxiliares

**O equipamento:** Baterias e retificadores que alimentam proteção e comando. **Por que manter:** Garante que a proteção funcione mesmo sem alimentação externa.

## O que a skill faz

Gera quatro documentos Word (.docx) para sistema auxiliar em corrente contínua: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de sistema auxiliar em corrente contínua para a Usina Exemplo, documento DOC-001."*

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
| `sistema-auxiliar-cc-inspecao.docx` | Ficha de inspeção visual |
| `sistema-auxiliar-cc-preventiva.docx` | Ficha de manutenção preventiva |
| `sistema-auxiliar-cc-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `sistema-auxiliar-cc-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Observar baterias quanto a estufamento
2. Ler tensão do retificador
3. Verificar ventilação
4. Checar alarmes

### Manutenção preventiva · periodicidade sugerida: anual

1. Limpar polos
2. Reapertar interligações
3. Revisar retificador

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Medir tensão por elemento
2. Medir impedância interna
3. Executar teste de descarga

## Como executar

Descompacte `20-sistema-auxiliar-cc.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
