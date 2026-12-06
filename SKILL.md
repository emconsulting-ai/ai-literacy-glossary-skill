---
name: ai-literacy-glossary
description: Cria glossários e verbetes de literacia em IA para profissionais não técnicos (conceito, explicação simples, "ilustrando o conceito" e exemplo prático com fonte citada), organizados em níveis de dificuldade crescente e exportados para Word (.docx) ou Markdown. Use quando pedirem um glossário de IA, verbetes de IA, "um conceito de IA por dia", material de alfabetização/literacia em IA para equipes, apostila de termos de IA ou revisão de verbetes existentes.
---

# AI Literacy Glossary (Glossário de Literacia em IA)

Transforma uma lista de termos de IA (ou um tema/público) em verbetes curtos, corretos e fáceis de ler para quem **não é técnico**, com estrutura fixa e fontes verificáveis.

## Quando usar

- "Monte um glossário de IA para o time comercial / jurídico / RH"
- "Escreva 30 verbetes de IA, do básico ao avançado"
- "Um conceito de IA por dia para o nosso canal interno"
- "Revise estes verbetes e padronize"

## Fluxo

1. **Briefing mínimo** (pergunte só o que faltar): público (área, nível), quantidade de termos, idioma, formato de saída (.docx padrão, ou Markdown), se há lista de termos pronta.
2. **Índice primeiro.** Antes de escrever, monte o índice completo de termos distribuídos pelos níveis (ver `references/levels.md`). Cada termo aparece uma única vez; termos que dependem de outros vêm depois deles. Mostre o índice quando o usuário quiser validar; se ele já pediu a produção completa, siga.
3. **Escreva em lotes** (ex.: um nível por vez), sempre no formato de verbete abaixo.
4. **Verifique as fontes.** Todo exemplo prático real precisa de fonte com link (preferir fonte primária: anúncio oficial, paper, documentação, órgão público, veículo reconhecido). Se não for possível verificar, troque por um exemplo genérico e marque `"fonte": null` — nunca invente dados, empresas, números ou links.
5. **Exporte** com `scripts/build_glossary.py` (JSON → .docx e/ou .md), um arquivo por nível ou um único arquivo.
6. **Revise** com o checklist editorial antes de entregar.

## Formato do verbete

| Campo | Regra |
|---|---|
| `termo` | Nome usual em português; termo em inglês entre parênteses se for o mais conhecido. |
| `nivel` | 1 a 12 (ver `references/levels.md`). |
| `definicao` | 1–2 frases, sem jargão. Se um jargão for inevitável, explique-o na mesma frase. |
| `ilustrando_o_conceito` | Analogia do dia a dia, 2–4 frases. É o coração do verbete. |
| `exemplo_pratico` | Uso concreto no trabalho ou no mundo real, 2–4 frases. |
| `fonte` | `{titulo, url}` do exemplo prático real, ou `null` se o exemplo for genérico/ilustrativo. Vai para o rodapé da página no .docx. |
| `veja_tambem` | 0–3 termos relacionados já presentes no glossário. |

Exemplo completo em `examples/glossary-sample.json`.

## Regras editoriais

- Escreva para um profissional inteligente que nunca estudou computação.
- Frases curtas, voz ativa, segunda pessoa quando ajudar ("imagine que você...").
- **Evite travessões (—)**; prefira vírgula, ponto ou dois-pontos.
- Não exagere capacidades nem riscos; diga o que a tecnologia faz e o que ela não faz.
- Datas e números mudam rápido: em exemplos com números, cite a data da fonte.
- Nada de marcas ou casos de clientes privados como exemplo; use casos públicos e verificáveis.
- Consistência: o mesmo termo é sempre escrito do mesmo jeito em todo o glossário.

## Checklist antes de entregar

- [ ] Índice sem termos duplicados e com progressão de dificuldade coerente
- [ ] Todos os verbetes com os 5 campos obrigatórios preenchidos
- [ ] Todo exemplo real com fonte e link funcionando; exemplos genéricos com `fonte: null`
- [ ] Nenhum travessão sobrando (`grep "—"`)
- [ ] `veja_tambem` só aponta para termos existentes (o script avisa)
- [ ] Arquivo .docx abre e as notas de rodapé/fontes aparecem

## Arquivos

- `scripts/build_glossary.py` — valida o JSON e gera `.docx` (python-docx) e/ou `.md`.
- `references/levels.md` — os 12 níveis de dificuldade com termos sugeridos.
- `examples/glossary-sample.json` — 12 verbetes de exemplo (1 por nível).
