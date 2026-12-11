# 24 · Gerador diesel de emergência

[Índice da documentação](README.md) · [Baixar a skill](../skills/24-gerador-diesel.zip)

**Grupo:** Sistemas auxiliares

**O equipamento:** Fonte de reserva para cargas essenciais na falta de rede. **Por que manter:** Garante a partida quando necessário.

## O que a skill faz

Gera quatro documentos Word (.docx) para gerador diesel de emergência: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de gerador diesel de emergência para a Usina Exemplo, documento DOC-001."*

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
| `gerador-diesel-inspecao.docx` | Ficha de inspeção visual |
| `gerador-diesel-preventiva.docx` | Ficha de manutenção preventiva |
| `gerador-diesel-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `gerador-diesel-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Verificar nível de combustível e óleo
2. Observar vazamentos
3. Conferir bateria de partida
4. Checar líquido de arrefecimento

### Manutenção preventiva · periodicidade sugerida: anual

1. Trocar óleo e filtros
2. Revisar correias
3. Testar partida automática

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Executar teste com carga
2. Analisar óleo lubrificante
3. Medir isolamento do alternador

## Como executar

Descompacte `24-gerador-diesel.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
