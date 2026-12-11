# 02 · Transformador de aterramento

[Índice da documentação](README.md) · [Baixar a skill](../skills/02-transformador-aterramento.zip)

**Grupo:** Subestação

**O equipamento:** Cria uma referência de terra em redes que não têm neutro acessível. **Por que manter:** Mantém a proteção capaz de detectar faltas à terra.

## O que a skill faz

Gera quatro documentos Word (.docx) para transformador de aterramento: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de transformador de aterramento para a Usina Exemplo, documento DOC-001."*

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
| `transformador-aterramento-inspecao.docx` | Ficha de inspeção visual |
| `transformador-aterramento-preventiva.docx` | Ficha de manutenção preventiva |
| `transformador-aterramento-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `transformador-aterramento-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Procurar vazamentos
2. Observar pintura e corrosão
3. Conferir aterramento aparente
4. Verificar nível de óleo

### Manutenção preventiva · periodicidade sugerida: anual

1. Reapertar terminais
2. Limpar isoladores
3. Revisar caixa de ligação

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Medir resistência de isolamento
2. Termografar conexões
3. Medir resistência ôhmica

## Como executar

Descompacte `02-transformador-aterramento.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
