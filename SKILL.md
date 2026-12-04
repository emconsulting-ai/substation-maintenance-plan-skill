---
name: substation-maintenance-plan
description: "Gera checklists e procedimentos de manutenção preventiva de equipamentos de subestação/UFV (transformadores, reatores, autotransformadores, TCs/TPs) em dois formatos complementares: checklist de campo (PDF de 1 página) e procedimento operacional padrão (Word completo), e cria planos de manutenção novos para equipamentos sem exemplo, a partir de manuais de fabricante e normas ABNT. Use quando o usuário pedir um \"checklist de manutenção\", \"procedimento operacional/MNT\", \"plano de manutenção\" (PM.O&M...), inspeção preventiva de transformador/reator/autotransformador/TC/TP, ou mencionar O&M de UFV ou subestação."
---

# Manutenção preventiva de equipamentos de subestação e UFV

## O que esta skill faz

Gera dois tipos de documento de manutenção preventiva para equipes de O&M em
usinas fotovoltaicas (UFV) e subestações associadas, e também ajuda a criar planos de
manutenção **novos**, do zero, para equipamentos que ainda não têm nenhum exemplo pronto.

1. **Checklist de campo** — PDF de 1 página, densidade alta, usado em campo por técnicos durante
   a execução da manutenção (marca/checar item a item).
2. **Procedimento operacional** — documento Word completo (SOP), com objetivo, abrangência, EPIs,
   condições de segurança, documentos de referência e a mesma tabela de itens, usado como
   documento de gestão/auditoria do procedimento.

Os dois formatos descrevem a MESMA atividade de manutenção (mesmo equipamento, mesma
periodicidade) em dois níveis de detalhe diferentes — não são alternativas concorrentes, são
complementares. Quando o pedido do usuário não deixar claro qual dos dois ele quer, pergunte
objetivamente (ex.: "quer o checklist de campo (PDF de 1 página) ou o procedimento
completo (Word)? Ou os dois?").

## Antes de gerar qualquer documento: consulte o acervo de referência

Esta skill funciona melhor com um acervo de referência da sua operação (por exemplo, uma pasta
`referencia/`): plano mestre de cada equipamento, exemplos reais dos dois formatos e dados
técnicos de fabricante dos equipamentos novos. **Sempre** consulte esse acervo antes de montar
um documento novo; não invente a lista de atividades de memória.

Sugestão de organização:

- `referencia/README.md`: índice do acervo.
- `referencia/plano_mestre_<equipamento>.md`: texto de CADA atividade, por periodicidade
  (diária → trienal). O plano mestre do transformador elevador costuma ser o melhor arquétipo.
- `referencia/exemplos_checklist.md` e `referencia/exemplos_procedimento.md`: exemplos reais.
- `referencia/dados_tecnicos_<equipamento>.md`: folhas de dados, manual e plano de testes de
  fabricante para equipamentos sem checklist/procedimento pronto.

Se o equipamento e a periodicidade já existirem no acervo, **reutilize a lista de atividades
exatamente como está**. Se não existirem, siga "Criando um plano novo" e, ao final, ofereça
salvar o resultado no acervo.

## Formato 1 — Checklist de campo (PDF, 1 página por periodicidade)

Gerar com a skill `pdf` (ou `docx` + exportação/skill de PDF, o que for mais fiel à tabela).

**Identidade visual:** fundo branco; logo da empresa executora no canto superior esquerdo do cabeçalho; barras de cabeçalho de seção
(ex. "Dados do Empreendimento", "TRANSFORMADOR X", nome da subseção, "Dados dos equipamentos
utilizados", "Observações Gerais", "Registro de Mão de Obra") em **azul-marinho escuro
(quase preto)** com texto branco; cabeçalhos de coluna da tabela de itens em cinza claro;
bordas finas em todas as células; fonte sem serifa, tamanho pequeno (documento denso, tudo
cabe numa página ou duas).

**Estrutura, de cima para baixo:**

1. **Cabeçalho do documento** (tabela 2 colunas, canto superior direito): `N°:` (código do
   documento — ver convenção abaixo), `DATA:` (dd/mm/aaaa), `PÁGINA:` (ex. `1/1`, `1/2`),
   `VERSÃO:` (`Emissão Inicial` na primeira vez; depois `Revisão 01`, `Revisão 02`...).
   Ao lado, título: `CHECKLIST DE MANUTENÇÃO PREVENTIVA {DO(S)/DA(S)} {NOME DO EQUIPAMENTO}`.
2. Linha: `Documento de Referência: {código do plano mestre} - {nome completo do plano
   mestre}_Rev00` (ex. `PM-002 - PLANO DE INSPEÇÃO E MANUTENÇÃO DO TRANSFORMADOR
   ELEVADOR_Rev00`).
3. **Dados do Empreendimento** (tabela): Usina Fotovoltaica / Cliente — Cidade / Estado / País
   — Localização (lat, long) / Equipamento (nome completo + modelo/fabricante quando houver)
   + TAG.
4. Parágrafo fixo de segurança (reproduzir literalmente, ajustando apenas se o usuário pedir
   normas diferentes): *"Deverão ser atendidas as normas de segurança aplicáveis, tais como:
   NR-10 Básica e Complementar SEP, NR-35 e Análise Preliminar de Risco (APR) e/ou outras
   normas relacionadas às atividades pertinentes a execução dos trabalhos."*
5. **Bloco de título do equipamento** (barra escura, largura total): nome do equipamento (ex.
   `TRANSFORMADOR ELEVADOR 230/34.5 kV`).
6. **Tabela(s) de atividades**, uma por subgrupo (ex. "Inspeção Visual", "Manutenção
   preventiva elétrica", "Manutenção Preventiva Mecânica", "Inspeção Visual e Sensitiva no
   Tanque Principal"...). Colunas: `Item` (numeração hierárquica, ex. `15.3.7`) | `Atividade`
   (nome curto do subgrupo, mesclado quando várias linhas pertencem ao mesmo subgrupo) |
   `Descrição da atividade` | `Plano` (código do plano mestre) | `Conforme` (vazio, a
   preencher em campo) | `Não Conforme` (vazio) | `Observações` (limites/parâmetros
   operacionais quando aplicável, ex. "TEMPERATURA DO TOPO DO ÓLEO MÁXIMA 65 [°C]") |
   `Periodicidade` (repete a periodicidade do documento em toda linha).
7. **Dados dos equipamentos utilizados**: até 2 linhas de Instrumento/Fabricante/Modelo/N° de
   Série/Certificado de calibração — vazias, a preencher em campo.
8. **Observações Gerais**: bloco em branco (área grande).
9. **Registro de Mão de Obra**: 2 colunas "Data e horário de início das atividades" / "Data e
   horário de finalização das atividades", com "Assinatura do técnico mantenedor" /
   "Assinatura do supervisor" abaixo.
10. **Rodapé** (todas as páginas): dados de contato da empresa executora (nome, e-mail,
    telefone) — usar os dados do cliente/consultoria informados pelo usuário; se não informado,
    perguntar antes de inventar um contato.

**Convenção de numeração do documento (`N°:`):** `{CÓDIGO DA PLANTA}-{CÓDIGO DO
EQUIPAMENTO}-{CÓDIGO DA PERIODICIDADE}`, tudo maiúsculo, plantas e equipamento separados por
hífen. Exemplos: `UF1-TRA-AN` (UF1 = planta, TRA = transformador a óleo, AN = anual),
`UF2-TRSE-DI` (TRSE = transformador elevador, DI = diário), `UF2-TP-SM` (TP = transformador
de potencial, SM = semestral). Também aparece um padrão alternativo `CL-001 - {PERIODICIDADE}` em algumas revisões — preferir o padrão `{PLANTA}-{EQUIP}-{PERIODICIDADE}`
salvo indicação em contrário.

Códigos de periodicidade observados: `DI` (diário), `ME`/`MEN` (mensal), `TM` (trimestral),
`SM`/`SE` (semestral), `AN`/`NA` (anual), `TE` (trienal). Manter consistência com o exemplo
mais próximo do mesmo equipamento, se houver.

**Nome do arquivo de saída sugerido:** `{PLANTA}{EQUIPCODE}{PERIODCODE}__{PLANTA}__{NOME DO
EQUIPAMENTO}__{PERIODICIDADE}.pdf` (ex. `UF1TRAAN__UF1__TRANSFORMADOR_A_OLEO__ANUAL.pdf`),
seguindo o padrão dos exemplos.

## Formato 2 — Procedimento operacional (Word, documento completo)

Gerar com a skill `docx`.

**Identidade visual:** documento corporativo simples, sem cores fortes (o corpo é texto
preto sobre branco); títulos numerados (1., 1.1, 2., 2.1...); tabelas com bordas simples para
os blocos de dados (Frequência/Pessoal/Horas/Mão de obra/Tipo; Item/Procedimento;
Revisão/Data/Motivo).

**Estrutura (seguir a ordem e os títulos exatamente):**

```
SUMÁRIO  (com números de página — pode ser um campo de TOC automático do Word)
1. OBJETIVO:
   1.1 Objetivo
2. ABRANGÊNCIA:
   2.1 Área Responsável
   2.2 Áreas Envolvidas
3. INSPEÇÕES:
   3.1 Plantas/Localização/Equipamentos
   3.2 Objetivo
   3.3 Condições necessárias
   3.4 EPI's e EPC's
   3.5 Aprovisionamento
   3.6 Documentação necessária
   3.7 Documentos de Referência
   3.8 Notas
   3.9 Inspeção {Periodicidade} do {Equipamento}
       3.9.1 {Equipamento}.        <- tabela ITEM / PROCEDIMENTO
       3.9.2 Anotações
       3.9.3 Registro de medições
4. CONTROLE DE REVISÕES
```

**Conteúdo de cada bloco (usar os exemplos do acervo como referência literal; adaptar apenas
os campos específicos do equipamento/planta/periodicidade):**

- **1.1 Objetivo** — texto fixo, reutilizável para qualquer equipamento/periodicidade:
  *"Padronizar o serviço de Manutenção Preventiva em Transformadores e Autotransformadores,
  com segurança e excelência."* (trocar o(s) tipo(s) de equipamento se não for
  transformador/autotransformador).
- **2.1 Área Responsável** — "Engenharia de Manutenção" (fixo, salvo indicação em contrário).
- **2.2 Áreas Envolvidas** — "Equipe de O&M" (fixo).
- **3.1** — tabela Frequência/Pessoal Requerido/Horas Requeridas/Mão de Obra (HH)/Tipo de
  Manutenção (preencher com dados reais quando disponíveis; usar `xxHH` como placeholder
  quando não informado, como nos exemplos) + bloco "Plantas/Localização/Equipamentos" com 2
  placeholders de foto ("INSERIR FOTO PANORÂMICA") e o nome da subestação/planta + tipo de
  equipamento.
- **3.2 Objetivo** — variar conforme periodicidade: diária/mensal = inspeção
  preventiva/visual (equipamento energizado, foco em leitura de grandezas); trimestral =
  inspeção visual e sensitiva (equipamento pode seguir energizado); semestral = inspeção
  preditiva/termográfica (energizado, sob carga representativa); anual/trienal = manutenção
  preventiva elétrica/mecânica completa (equipamento **desligado, seccionado e aterrado**).
  Seguir esse padrão de "condições necessárias" ao decidir o texto.
- **3.4 EPI's e EPC's** — lista fixa observada: Capacete de segurança; Botas de segurança;
  Luvas em material de PVC, Neoprene ou látex; Óculos de proteção com ou sem grau; Vestimenta
  antichama classe 2. Ajustar apenas se a atividade exigir EPI adicional (ex. trabalho em
  altura, blindagem contra arco elétrico em manutenção com equipamento energizado).
- **3.5 Aprovisionamento** — Smartphone/tablet com app de gestão instalado; rádio de
  comunicação; sacos de lixo; galão de água mineral; panos de limpeza (mais itens
  específicos da atividade, ex. torquímetro calibrado para reaperto, binóculo/monóculo para
  leituras em altura).
- **3.6 Documentação necessária** — lista fixa: OS aprovada; APR preenchida; PT aprovada;
  Certificado de treinamento NR-10 e NR-35; Controle de FISPQ pelo SSO; Procedimento
  de SSO da empresa; Procedimento de resposta e emergência da UFV; Checklist de veículos.
- **3.7 Documentos de Referência** — norma(s) ABNT aplicável ao equipamento (ex. NBR 5356-1
  para transformadores de potência — ver acervo de normas se precisar apontar a parte
  correta), NR aplicável (geralmente NR-10 SEP), manual do fabricante.
- **3.8 Notas** — notas de segurança padrão (reproduzir as 3 do exemplo quando fizer sentido:
  proibição de atividade em altura sem equipamento apropriado; uso de binóculo/monóculo para
  leitura remota; exigência de capacitação NR-10/NR-35).
- **3.9.1 tabela ITEM/PROCEDIMENTO** — a lista de atividades da periodicidade (mesma fonte que
  alimenta o checklist de campo equivalente — puxar do acervo).
- **3.9.2 Anotações** — registros que o técnico deve anotar durante a execução (ex. leituras
  de TAP, temperatura, contadores) — específico da periodicidade/equipamento.
- **3.9.3 Registro de medições** — frase fixa de fechamento sobre abertura de solicitação de
  serviço (SS) para anomalias encontradas.
- **4. Controle de Revisões** — tabela Revisão/Data/Motivo, iniciar em `00` / data de emissão
  / "Emissão inicial".

**Convenção de nome de arquivo/código:** `procedimento_MNT{número sequencial de 5 dígitos}_{CÓDIGO
DA PLANTA}__TRANSFORMADOR__{NOME DA UFV}__{PERIODICIDADE}.docx` (o número sequencial MNT é
contínuo entre documentos — ao criar um novo, use o próximo número disponível; se não souber
o último número usado, pergunte ao usuário ou deixe um placeholder claro `MNT_____` para ele
preencher).

## Catálogo de equipamentos (preencha com o seu)

| Equipamento | Código do plano mestre | Periodicidades usuais |
|---|---|---|
| Transformador a óleo | PM-001 | Trimestral, Semestral, Anual |
| Transformador elevador | PM-002 | Diário, Mensal, Trimestral, Semestral, Anual, Trienal |
| Transformador de potencial (TP) | PM-003 | Anual |
| Reator de neutro / reator de linha | *(a criar)* | — |
| Autotransformador | *(a criar)* | — |
| Transformador de corrente (TC) | *(a criar a partir do Plano de Inspeção e Testes do fabricante)* | — |

Ao criar um documento novo, sempre confirme com o usuário a planta/UFV/cliente/localização
corretos; não reaproveite dados de outra planta por padrão.

## Criando um plano de manutenção novo (equipamento sem exemplo pronto)

Para reator de neutro, reator de linha, autotransformadores e TC/TP (ou qualquer equipamento
futuro sem exemplo), siga este processo:

1. **Leia a folha de dados técnicos e o manual do fabricante** do equipamento (no acervo, em
   `referencia/dados_tecnicos_<equipamento>.md`, ou anexados na conversa) — extraia
   parâmetros críticos (temperaturas limite, níveis de óleo, tensões nominais/máximas,
   componentes principais: buchas, relé Buchholz, comutador de carga, radiadores,
   desumidificador de ar, TCs de bucha etc.) e qualquer tabela de manutenção/intervalos que o
   próprio manual já sugira.
2. **Identifique a norma ABNT aplicável** (NBR 5356 partes 1-7/11 para transformadores de
   potência e reatores; NBR 9368 para TPs até 145 kV; NBR 5034/10202 para buchas; NBR 7274
   para interpretação de gases dissolvidos/cromatografia) e cite-a nos "Documentos de
   Referência".
3. **Espelhe a estrutura de periodicidades do plano mestre do transformador elevador**
   (arquétipo mais completo do acervo), adaptando o conteúdo técnico ao equipamento:
   - *Diária/Mensal* — inspeção visual sensitiva, equipamento energizado: leitura de
     temperatura ambiente/óleo/enrolamento, nível de óleo, carga, tensão, ruído.
   - *Trimestral* — inspeção visual e sensitiva mais aprofundada nos acessórios (buchas,
     radiadores, comutador se houver, sistema de ventilação, desumidificador de ar, tanque,
     aterramento), ainda energizado.
   - *Semestral* — inspeção preditiva/termográfica (energizado, sob carga representativa) +
     coleta de óleo para análise físico-química (quando aplicável).
   - *Anual* — manutenção preventiva elétrica e mecânica completa, equipamento desligado/
     seccionado/aterrado: reaperto de conexões e buchas com torquímetro, inspeção de
     vazamentos, limpeza e conservação, testes funcionais de relés/sensores.
   - *Trienal* (se o equipamento for crítico o bastante, como transformadores/reatores de
     potência) — ensaios elétricos completos (resistência de isolamento, fator de potência,
     capacitância, resistência ôhmica, relação de transformação) comparando com os valores de
     fábrica, além de tudo o que entra na manutenção anual.
   - Para TC/TP, adaptar a partir do Plano de Inspeção e Testes (PIT) de fabricante disponível
     no acervo, que já traz ensaios de rotina (resistência dos enrolamentos, relação/exatidão,
     polaridade, estanqueidade) e de óleo isolante (rigidez dielétrica, teor de água,
     cromatografia) com as normas correspondentes — esses viram a base da periodicidade anual/
     trienal.
4. **Gere o plano mestre** (mesmo layout do PM-002: capa de controle com
   Elaborado/Aprovado/Emissão/Revisão, sumário, objetivo, campo de aplicação, normas
   aplicáveis, documentos de referência, abrangência, controle de riscos, definição/
   características/componentes do equipamento, plano de manutenção por periodicidade,
   controle de revisões) e, a partir dele, os checklists de campo e/ou procedimentos operacionais por
   periodicidade, seguindo exatamente os formatos já especificados acima.
5. **Deixe explícito no documento** que se trata de um plano recém-elaborado e que o campo
   "Aprovado" deve ser preenchido por um engenheiro responsável antes do uso em campo — não
   afirme conformidade normativa definitiva, apenas que o plano foi elaborado com base no
   manual do fabricante e nas normas ABNT citadas.
6. **Ofereça salvar o plano gerado no acervo** (`referencia/` ou `planos/`) para
   que fique disponível como exemplo em usos futuros da skill.

## Checklist final antes de entregar

- Confirme com o usuário (se ainda não informado): planta/UFV, cliente, cidade/estado/país,
  coordenadas, TAG do equipamento, periodicidade, formato(s) desejado(s) (checklist/procedimento/ambos).
- Reaproveite literalmente a lista de atividades de um exemplo/plano mestre existente sempre
  que o equipamento+periodicidade já estiverem no acervo.
- Campos de preenchimento em campo (Conforme/Não Conforme, instrumentos, observações,
  assinaturas, datas/horários) ficam **vazios** — são preenchidos pelo técnico, não pela
  skill.
- Gere o arquivo com a skill `pdf` (checklist de campo) ou `docx` (procedimento operacional), entregue o arquivo e pergunte se o usuário quer que o exemplo vá para o acervo.