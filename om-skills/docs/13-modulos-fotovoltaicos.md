# 13 · Módulos fotovoltaicos

[Índice da documentação](README.md) · [Baixar a skill](../skills/13-modulos-fotovoltaicos.zip)

**Grupo:** Usina solar

**O equipamento:** Convertem a luz solar em energia elétrica em corrente contínua. **Por que manter:** Recupera geração perdida por sujeira, trincas e conectores defeituosos.

## O que a skill faz

Gera quatro documentos Word (.docx) para módulos fotovoltaicos: três fichas de campo e um plano de inspeção e manutenção. O texto das atividades vem do catálogo em JSON; o agente não redige atividades.

## Quando usar

Peça ao agente, por exemplo: *"Gere os documentos de manutenção de módulos fotovoltaicos para a Usina Exemplo, documento DOC-001."*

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
| `modulos-fotovoltaicos-inspecao.docx` | Ficha de inspeção visual |
| `modulos-fotovoltaicos-preventiva.docx` | Ficha de manutenção preventiva |
| `modulos-fotovoltaicos-preditiva.docx` | Ficha de manutenção preditiva e ensaios |
| `modulos-fotovoltaicos-plano.docx` | Plano com as três listas e campos a preencher: características técnicas, componentes, equipe e horas, EPIs e EPCs |

Cada ficha traz número, revisão, data, instalação, TAG, nota de segurança, tabela com colunas Conforme / Não conforme / Observações / Periodicidade, instrumentos utilizados e assinaturas.

## Atividades incluídas

### Inspeção visual · periodicidade sugerida: mensal

1. Procurar vidros trincados
2. Observar sujidade e sombreamento
3. Verificar conectores
4. Checar fixação

### Manutenção preventiva · periodicidade sugerida: anual

1. Lavar módulos
2. Reorganizar cabos
3. Reapertar grampos

### Manutenção preditiva e ensaios · periodicidade sugerida: anual

1. Traçar curva I-V por amostragem
2. Termografar com drone
3. Fazer eletroluminescência

## Como executar

Descompacte `13-modulos-fotovoltaicos.zip` e, dentro da pasta:

```bash
pip install python-docx
python scripts/gerar.py --instalacao "Usina Exemplo" --numero DOC-001
```

## Como adaptar

Edite `equipamento.json`: troque os itens e as periodicidades pelos do seu plano de manutenção e do fabricante.

> **Atenção:** Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
