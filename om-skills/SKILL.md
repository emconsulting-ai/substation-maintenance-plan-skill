---
name: substation-solar-om-documents
description: Gera fichas e planos de manutenção em .docx para equipamentos de subestações e usinas solares. Use para checklist, plano por equipamento ou plano mestre.
---

# Documentos de O&M

30 equipamentos em `catalogo/`. Pergunte equipamento, instalação e número do documento, rode o script e entregue os arquivos sem acrescentar conteúdo.

```bash
pip install python-docx
python scripts/gerar.py --tipo todos --ativos inversores --instalacao "<INSTALAÇÃO>" --numero "<NÚMERO>"
python scripts/gerar.py --tipo mestre --instalacao "<INSTALAÇÃO>"
```

> Conteúdo genérico e ilustrativo. Substitua pelas atividades do seu plano de manutenção e do fabricante, com validação de engenharia, antes de usar em campo.
