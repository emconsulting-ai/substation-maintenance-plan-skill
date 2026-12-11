# 18 · Transformador de serviço auxiliar

[Índice da documentação](README.md) · [Baixar a skill](../skills/18-transformador-servico-auxiliar.zip)

**Grupo:** Sistemas auxiliares

**O equipamento:** Alimenta as cargas internas da instalação. **Por que manter:** Evita a perda de alimentação dos sistemas de apoio.

## O que a skill faz

Gera quatro documentos Word (.docx) para transformador de serviço auxiliar: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de transformador de serviço auxiliar para a Usina Exemplo, documento DOC-001."*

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
| `transformador-servico-auxiliar-inspecao.docx` | Ficha de inspeção visual |
| `transformador-servico-auxiliar-preventiva.docx` | Ficha de manutenção preventiva |
| `transformador-servico-auxiliar-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `transformador-servico-auxiliar-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Procurar vazamentos
2. Verificar temperatura
3. Observar buchas
4. Avaliar ruído

### Manutenção preventiva · periodicidade sugerida: anual

1. Reapertar conexões
2. Limpar corpo e buchas
3. Testar proteções próprias

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Medir resistência de isolamento
2. Analisar óleo
3. Termografar terminais

## Como executar

Descompacte `18-transformador-servico-auxiliar.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
