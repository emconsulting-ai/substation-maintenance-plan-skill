# 27 · Estruturas do pátio da subestação

[Índice da documentação](README.md) · [Baixar a skill](../skills/27-patio-subestacao.zip)

**Grupo:** Segurança e infraestrutura

**O equipamento:** Estruturas, brita, drenagem, cercas e canaletas do pátio. **Por que manter:** Preserva a segurança de pessoas e a integridade das estruturas.

## O que a skill faz

Gera quatro documentos Word (.docx) para estruturas do pátio da subestação: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de estruturas do pátio da subestação para a Usina Exemplo, documento DOC-001."*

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
| `patio-subestacao-inspecao.docx` | Ficha de inspeção visual |
| `patio-subestacao-preventiva.docx` | Ficha de manutenção preventiva |
| `patio-subestacao-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `patio-subestacao-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Observar corrosão
2. Verificar brita e drenagem
3. Conferir cercas e portões
4. Checar canaletas

### Manutenção preventiva · periodicidade sugerida: anual

1. Retocar pintura
2. Reapertar parafusos
3. Limpar canaletas

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Medir espessura de galvanização
2. Inspecionar fundações
3. Medir tensão de toque e passo

## Como executar

Descompacte `27-patio-subestacao.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
