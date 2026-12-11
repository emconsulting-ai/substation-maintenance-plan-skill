# Substation Maintenance Plan Skill

> Gera checklists de campo e procedimentos operacionais de manutenção preventiva para transformadores, reatores, autotransformadores e TCs/TPs de subestações e usinas fotovoltaicas.

**Energia · O&M · Manutenção** · Open source por [Movimento.ai](https://www.movimento.ai)

*English:* Generates field checklists and SOPs for preventive maintenance of substation and solar-plant equipment (transformers, reactors, autotransformers, CTs/VTs).

## O que faz

- Checklist de campo (PDF de 1 página) e procedimento completo (Word) para a mesma atividade
- Periodicidades de diária a trienal, com condições de segurança (NR-10, NR-35)
- Roteiro para criar plano mestre novo a partir do manual do fabricante e das normas ABNT
- Convenções de numeração e controle de revisões

## Como usar

Este repositório é uma **Agent Skill** (formato `SKILL.md`), pronta para o Claude e outros agentes compatíveis.

1. Baixe o repositório como `.zip` (ou `git clone`).
2. No Claude, adicione a pasta como skill (Configurações → Capabilities → Skills), ou copie para `~/.claude/skills/` no Claude Code.
3. Peça a tarefa em linguagem natural; a skill é acionada pela descrição no `SKILL.md`.

Os scripts também rodam isoladamente; veja o `SKILL.md` para comandos e dependências.

## Arquivos

- `SKILL.md`

## Mais skills: O&M de subestações e usinas solares

A pasta [om-skills](om-skills/README.md) traz 31 skills com conteúdo ilustrativo, cada uma [documentada](om-skills/docs/README.md).

## Privacidade

Todos os exemplos, parâmetros e nomes deste repositório são fictícios ou foram anonimizados. Nenhum dado de cliente está incluído.

## Sobre a Movimento.ai

A [Movimento.ai](https://www.movimento.ai) é uma consultoria de estratégia e implementação de IA: assessment, governança, agentes, skills e treinamento. Quer adaptar este material para a sua operação? [Agende uma conversa](https://calendly.com/eniomoraes/30min).

Veja todos os projetos abertos em [movimento-ai-open-skills](https://github.com/emconsulting-ai/movimento-ai-open-skills).

## Licença

[MIT](LICENSE) © 2026 Movimento.ai
