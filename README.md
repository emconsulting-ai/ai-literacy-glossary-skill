# AI Literacy Glossary Skill · Glossário de Literacia em IA

Skill para Claude (formato Agent Skill) que cria **glossários e verbetes de literacia em IA** para profissionais não técnicos: definição simples, um bloco "ilustrando o conceito" com analogia do dia a dia, um exemplo prático com fonte citada e referências cruzadas, organizados em **12 níveis de dificuldade crescente** e exportados para Word (.docx) ou Markdown.

> **English summary.** An Agent Skill for Claude that writes AI-literacy glossaries for non-technical professionals. Each entry has a plain-language definition, an everyday analogy ("illustrating the concept"), a practical example with a cited source, and cross-references, arranged across 12 levels from basic to advanced. A Python script checks the JSON and exports it to .docx or Markdown. Content is in Brazilian Portuguese; the structure works in any language.

## Para que serve

- Programas de alfabetização em IA para equipes (comercial, jurídico, RH, operações)
- Série "um conceito de IA por dia" para canais internos ou redes sociais
- Apostilas e materiais de apoio para treinamentos e cursos
- Padronizar e revisar verbetes já escritos

## Como usar como skill no Claude

1. Baixe este repositório (ou só a pasta) e compacte-o em `.zip` com o `SKILL.md` na raiz.
2. No Claude, vá em **Configurações → Capacidades → Skills** e envie o `.zip` (ou, no Claude Code, copie a pasta para `~/.claude/skills/ai-literacy-glossary/`).
3. Peça, por exemplo: *"Monte um glossário de IA com 36 termos para o time jurídico, do básico ao avançado, em Word."*

O Claude vai propor o índice por nível, escrever os verbetes em lotes, verificar fontes e gerar o arquivo.

### Uso direto do script

```bash
pip install python-docx
python scripts/build_glossary.py examples/glossary-sample.json --docx glossario.docx --md glossario.md
python scripts/build_glossary.py examples/glossary-sample.json --docx-por-nivel saida/
```

O script valida campos obrigatórios, níveis (1 a 12), termos duplicados, fontes com URL, referências cruzadas e avisa sobre travessões.

## Arquivos

| Arquivo | Descrição |
|---|---|
| `SKILL.md` | Instruções da skill: fluxo, formato do verbete, regras editoriais e checklist |
| `references/levels.md` | Os 12 níveis de dificuldade com termos sugeridos |
| `examples/glossary-sample.json` | 12 verbetes de exemplo (1 por nível) |
| `scripts/build_glossary.py` | Validador e exportador JSON → .docx / .md |

## Privacidade

Todos os verbetes de exemplo foram escritos para este repositório e usam apenas casos genéricos ou fontes públicas (artigos científicos e legislação). Não há dados de clientes, pessoas, empresas atendidas ou conteúdo proprietário.

## Sobre a Movimento.ai

A [Movimento.ai](https://www.movimento.ai) ajuda empresas a adotar IA de forma prática e segura: treinamentos, assessments, agentes e skills sob medida.
Quer levar um programa de literacia em IA para o seu time? [Agende uma conversa de 30 minutos](https://calendly.com/eniomoraes/30min).

## Licença

MIT. Veja [LICENSE](LICENSE).
