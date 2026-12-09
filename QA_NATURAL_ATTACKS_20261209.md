# FCP — prova em jogo dos ataques naturais | 09/12/2026

## ANTES

A auditoria encontrou seis pacotes sem ataque natural — filhote, jovem e adulto da **Sereia** e do **Ent**. As outras seis espécies já tinham ataque natural nas três fases. A criação anterior de personagem `QAMODS20261208` não servia para validar atualizações posteriores porque as skills daquele grupo já estavam gravadas.

## AGORA — teste real com os mods ativos

- Build: **Thea 2 v2.1400.0687**.
- Branch experimental: `feature/all-species-natural-attacks-20261209`, implementação commit `76c3bb0`.
- Criado perfil novo **QAATAQUES1209**, Dzievanna (Natureza/Harmonia). Selecionadas as cartas **Adicionar: Filhote de Ent** e **Adicionar: Filhote de Sereia**, dois pontos cada; total de 4/7 pontos na seleção.
- Foi criada uma campanha nova do zero com dois personagens: **QA Ent** (escolhido) e **Mermaid Spawn**.
- Na tela real **Characters List**, precisou-se percorrer **três páginas de habilidades** em cada criatura para alcançar as habilidades próprias.
- **Mermaid Spawn:** `Golpe de Cauda` presente, com **novo ícone de cauda** e texto em português: *Ataque natural físico de primeira linha. A cauda da sereia golpeia com a força da maré; escala com Misticismo.* Tooltip indicou `0.7 (9.2)` e `5.5 (7.5)` (são valores EXIBIDOS na ficha, não o dano realmente aplicado em um golpe).
- **QA Ent:** `Golpe de Galho` presente, com **novo ícone de ramo** e texto em português: *Ataque físico natural de primeira linha. O ent golpeia com seu galho; escala com Força.* Tooltip indicou `0.7 (6.9)` e `5.5 (8.0)`.
- A instalação do FCP está no estado candidato e tem backup do conteúdo anterior, checksums e `RESTORE_FCP_NATURAL_ATTACKS.py` na pasta de auditoria. Não rodar reset/checkouts sobre o mod instalado enquanto esses arquivos estiverem em teste.
- **55/55 arquivos originais** de perfis/saves conferidos por SHA-256 sem alteração ou desaparecimento.
- A nova campanha QA foi salva no perfil separado; perfil **Laplace** restaurado como selecionado e o jogo foi fechado normalmente.

## Evidências

- [Mermaid Spawn — Golpe de Cauda](docs/evidence/FCP_mermaid_tail_in_game.jpg)
- [Ent Sapling — Golpe de Galho](docs/evidence/FCP_ent_branch_in_game.jpg)
- [Skill antiga equivocada em personagem QA anterior](docs/evidence/FCP_old_QA_golemancer_mixed_skill.jpg)

Capturas originais sem compressão em `Documentos/Thea2_3D_Lab/auditoria/natural_attack_stage_20261209/`.

## DEPOIS

1. Testar o **uso real em uma batalha por cartas** e verificar cálculo, posição e dano aplicado.
2. Verificar os seis pacotes jovens/adultos da Sereia e Ent com criaturas geradas em campanha QA, incluindo evolução e manutenção de skills.
3. A interface mistura numerosos símbolos nativos/genéricos e as habilidades FCP aparecem apenas na terceira página. **Não se constatou que elas estejam faltando**; precisa-se investigar a ordem e o excesso de habilidades sem alterar globalmente os subskills vanilla.
4. Refinar a arte dos novos ícones para um conjunto final homogêneo com todos os oito tipos de criatura, raças, passivas e habilidades ativas. Os dois PNGs atuais são a primeira iteração comprovada no motor.
5. Testar a visualização real de `Wolf1/Wolf2/Wolf3` para Lobo Lunar e `Snake/Snake2/SnakeRoyal` para Basilisco. Os modelos nativos são candidatos viáveis e não precisam ser substituídos se funcionarem bem.
6. O log da sessão trouxe avisos de terreno/cache e duas mensagens `[ERROR] Getting unexpected ID of CHListFilter / CHListPgNr of type System.Int32` durante o uso da lista de personagens; analisar à parte. Não atribuir essas mensagens ao novo ataque sem isolamento.

### Critério de aprovação

**Aprovado até o nível de carga e aparição na ficha:** XML, habilidade, iconografia e tooltip. **Ainda não aprovado:** execução real do golpe, evolução em idades posteriores, equilíbrio real de dano e padrão visual final.
