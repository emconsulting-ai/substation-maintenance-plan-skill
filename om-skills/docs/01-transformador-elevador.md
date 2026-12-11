# 01 · Transformador elevador a óleo

[Índice da documentação](README.md) · [Baixar a skill](../skills/01-transformador-elevador.zip)

**Grupo:** Subestação

**O equipamento:** Eleva a tensão da geração para o nível de conexão com a rede. **Por que manter:** É um ativo crítico: uma falha pode interromper o escoamento de toda a energia.

## O que a skill faz

Gera quatro documentos Word (.docx) para transformador elevador a óleo: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de transformador elevador a óleo para a Usina Exemplo, documento DOC-001."*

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
| `transformador-elevador-inspecao.docx` | Ficha de inspeção visual |
| `transformador-elevador-preventiva.docx` | Ficha de manutenção preventiva |
| `transformador-elevador-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `transformador-elevador-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Verificar vazamentos de óleo
2. Conferir indicadores de nível e temperatura
3. Observar buchas quanto a trincas e sujeira
4. Avaliar ruído e vibração

### Manutenção preventiva · periodicidade sugerida: anual

1. Reapertar conexões elétricas e de aterramento
2. Testar ventiladores e comandos
3. Verificar secador de ar
4. Limpar buchas e radiadores

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Termografar conexões e buchas
2. Analisar óleo isolante
3. Medir resistência de isolamento

## Como executar

Descompacte `01-transformador-elevador.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
