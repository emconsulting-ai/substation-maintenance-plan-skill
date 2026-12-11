# 06 · Chaves seccionadoras

[Índice da documentação](README.md) · [Baixar a skill](../skills/06-chaves-seccionadoras.zip)

**Grupo:** Subestação

**O equipamento:** Isolam visivelmente trechos do circuito para manobra e manutenção. **Por que manter:** Preserva contatos, alinhamento e intertravamentos.

## O que a skill faz

Gera quatro documentos Word (.docx) para chaves seccionadoras: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de chaves seccionadoras para a Usina Exemplo, documento DOC-001."*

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
| `chaves-seccionadoras-inspecao.docx` | Ficha de inspeção visual |
| `chaves-seccionadoras-preventiva.docx` | Ficha de manutenção preventiva |
| `chaves-seccionadoras-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `chaves-seccionadoras-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Observar alinhamento das lâminas
2. Verificar isoladores
3. Conferir travas e cadeados
4. Checar placas de identificação

### Manutenção preventiva · periodicidade sugerida: anual

1. Lubrificar articulações
2. Ajustar contatos
3. Testar intertravamentos

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Termografar contatos
2. Medir resistência de contato
3. Medir esforço de manobra

## Como executar

Descompacte `06-chaves-seccionadoras.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
