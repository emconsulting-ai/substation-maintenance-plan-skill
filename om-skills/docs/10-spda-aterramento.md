# 10 · SPDA e aterramento

[Índice da documentação](README.md) · [Baixar a skill](../skills/10-spda-aterramento.zip)

**Grupo:** Subestação e usina

**O equipamento:** Captores, descidas e malha que conduzem descargas e correntes de falta para a terra. **Por que manter:** Protege pessoas e equipamentos.

## O que a skill faz

Gera quatro documentos Word (.docx) para spda e aterramento: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de spda e aterramento para a Usina Exemplo, documento DOC-001."*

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
| `spda-aterramento-inspecao.docx` | Ficha de inspeção visual |
| `spda-aterramento-preventiva.docx` | Ficha de manutenção preventiva |
| `spda-aterramento-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `spda-aterramento-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Verificar captores
2. Observar descidas
3. Conferir caixas de inspeção
4. Procurar conexões rompidas

### Manutenção preventiva · periodicidade sugerida: anual

1. Reapertar conectores
2. Tratar oxidação
3. Recompor proteções mecânicas

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Medir continuidade
2. Medir resistência de aterramento
3. Avaliar equipotencialização

## Como executar

Descompacte `10-spda-aterramento.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
