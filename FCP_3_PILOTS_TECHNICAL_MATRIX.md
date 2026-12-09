# Fantastic Creatures Plus — matriz técnica: Mermaid Spawn, Wolf Pup, Ent Sapling

Fonte: XMLs reais da instalação do Thea 2, incluindo subskills da base do jogo.
ESTADO: diagnóstico, plano de ícones e ordem. Ícones planejados não foram criados ou registrados. Nenhum save ou arquivo do mod instalado foi alterado.

## Como ler os campos

- Ordem atual XML: posição de GuarantedSkill em DB/SkillPacks.xml; não foi comprovada como slot fixo no menu.
- Ordem desejada: hierarquia visual proposta, sem modificar a distribuição das skills.
- IconName da skill: símbolo da ficha; IconName da subskill e ShortInfo.TriggerIcon: outras duas fontes visuais.
- Raças são entradas de Races.xml e Creatures.xml; nenhuma dessas três espécies possui profissão.

## Raças

| Raça | Fases | Ícone atual | Situação |
|---|---|---|---|
| Mermaid | Filhote, Jovem, Adulto | FCPLineageMermaid (768px) | Refinar para tamanho de ficha |
| Wolf | Filhote, Jovem, Adulto | FCPLineageWolf (768px) | Refinar para tamanho de ficha |
| Ent | Filhote, Jovem, Adulto | FCPLineageEnt (768px) | Refinar para tamanho de ficha |

## Matriz compacta

### Mermaid
**Filhote — SKILL_PACK-FCP_CHILD_MERMAID**

| XML → proposta | Skill | Função | IconName atual | Ícone planejado | Camada |
|---|---|---|---|---|---|
| 1 → 1 | SKILL-FCP_CHILD_MERMAID_GROW | Passiva / Misticismo | FCPLineageMermaid | FCPUIMermaidMysticism | Passiva de mundo |
| 2 → 2 | SKILL-FCP_CHILD_MERMAID_GROW_UP | Evolução | SkillChildrenGrowUp | FCPUIMermaidMaturity | Passiva de mundo |

**Jovem — SKILL_PACK-FCP_YOUNG_MERMAID**

| XML → proposta | Skill | Função | IconName atual | Ícone planejado | Camada |
|---|---|---|---|---|---|
| 1 → 1 | SKILL-FCP_YOUNG_MERMAID_ACTIVE | Controle de combate | FCPLineageMermaid | FCPUIMermaidTidalHold | Ação de combate |
| 2 → 2 | SKILL-FCP_YOUNG_MERMAID_AWAKENING | Passiva / Misticismo | FCPLineageMermaid | FCPUIMermaidAwakening | Passiva de mundo |
| 3 → 3 | SKILL-FCP_YOUNG_MERMAID_GROW_UP | Evolução | SkillChildrenGrowUp | FCPUIMermaidMaturity | Passiva de mundo |

**Adulto — SKILL_PACK-FCP_MERMAID**

| XML → proposta | Skill | Função | IconName atual | Ícone planejado | Camada |
|---|---|---|---|---|---|
| 1 → 1 | SKILL-FCP_ABYSSAL_SONG | Assinatura / controle | FCPSignatureMermaid | FCPSignatureMermaid | Ação de combate |
| 2 → 2 | SKILL-FCP_WATER_BREATHING | Passiva / proteção | FCPLineageMermaid | FCPUIMermaidWaterBreathing | Passiva de mundo |
| 3 → 3 | SKILL-FCP_DEEP_SIGHT | Passiva / percepção | FCPLineageMermaid | FCPUIMermaidDeepSight | Passiva de mundo |

### Wolf
**Filhote — SKILL_PACK-FCP_CHILD_WOLF**

| XML → proposta | Skill | Função | IconName atual | Ícone planejado | Camada |
|---|---|---|---|---|---|
| 1 → 2 | SKILL-FCP_CHILD_WOLF_GROW | Passiva / Percepção | FCPLineageWolf | FCPUIWolfPupPerception | Passiva de mundo |
| 2 → 3 | SKILL-FCP_CHILD_WOLF_GROW_UP | Evolução | SkillChildrenGrowUp | FCPUIWolfMaturity | Passiva de mundo |
| 3 → 1 | SKILL-FCP_NATURAL_WOLF | Ataque natural | FCPSignatureWolf | FCPUIWolfBite | Ação de combate |

**Jovem — SKILL_PACK-FCP_YOUNG_WOLF**

| XML → proposta | Skill | Função | IconName atual | Ícone planejado | Camada |
|---|---|---|---|---|---|
| 1 → 2 | SKILL-FCP_YOUNG_WOLF_ACTIVE | Ataque adicional / Bite | FCPLineageWolf | FCPUIWolfYoungBite | Ação de combate |
| 2 → 3 | SKILL-FCP_YOUNG_WOLF_AWAKENING | Passiva / movimento | FCPLineageWolf | FCPUIWolfMoonstride | Passiva de mundo |
| 3 → 4 | SKILL-FCP_YOUNG_WOLF_GROW_UP | Evolução | SkillChildrenGrowUp | FCPUIWolfMaturity | Passiva de mundo |
| 4 → 1 | SKILL-FCP_NATURAL_WOLF | Ataque natural | FCPSignatureWolf | FCPUIWolfBite | Ação de combate |

**Adulto — SKILL_PACK-FCP_WOLF**

| XML → proposta | Skill | Função | IconName atual | Ícone planejado | Camada |
|---|---|---|---|---|---|
| 1 → 2 | SKILL-FCP_MOON_HOWL | Assinatura / ataque | FCPSignatureWolf | FCPSignatureWolf | Ação de combate |
| 2 → 3 | SKILL-FCP_NIGHT_HUNTER | Passiva / percepção | FCPLineageWolf | FCPUIWolfNightHunter | Passiva de mundo |
| 3 → 1 | SKILL-FCP_NATURAL_WOLF | Ataque natural | FCPSignatureWolf | FCPUIWolfBite | Ação de combate |

### Ent
**Filhote — SKILL_PACK-FCP_CHILD_ENT**

| XML → proposta | Skill | Função | IconName atual | Ícone planejado | Camada |
|---|---|---|---|---|---|
| 1 → 1 | SKILL-FCP_CHILD_ENT_GROW | Passiva / Força | FCPLineageEnt | FCPUIEntSaplingStrength | Passiva de mundo |
| 2 → 2 | SKILL-FCP_CHILD_ENT_GROW_UP | Evolução | SkillChildrenGrowUp | FCPUIEntMaturity | Passiva de mundo |

**Jovem — SKILL_PACK-FCP_YOUNG_ENT**

| XML → proposta | Skill | Função | IconName atual | Ícone planejado | Camada |
|---|---|---|---|---|---|
| 1 → 1 | SKILL-FCP_YOUNG_ENT_ACTIVE | Ataque de galho | FCPLineageEnt | FCPUIEntBranchSwipe | Ação de combate |
| 2 → 2 | SKILL-FCP_YOUNG_ENT_AWAKENING | Passiva / vida | FCPLineageEnt | FCPUIEntBarkVigor | Passiva de mundo |
| 3 → 3 | SKILL-FCP_YOUNG_ENT_GROW_UP | Evolução | SkillChildrenGrowUp | FCPUIEntMaturity | Passiva de mundo |

**Adulto — SKILL_PACK-FCP_ENT**

| XML → proposta | Skill | Função | IconName atual | Ícone planejado | Camada |
|---|---|---|---|---|---|
| 1 → 1 | SKILL-FCP_ROOT_GRASP | Assinatura / controle | FCPSignatureEnt | FCPSignatureEnt | Ação de combate |
| 2 → 2 | SKILL-FCP_STONE_BARK | Passiva / proteção | FCPLineageEnt | FCPUIEntStoneBark | Passiva de mundo |
| 3 → 3 | SKILL-FCP_FOREST_GUARDIAN | Passiva / coleta | FCPLineageEnt | FCPUIEntForestGuardian | Passiva de mundo |

## Alertas técnicos verificados

1. Mermaid Spawn e Ent Sapling têm crescimento e amadurecimento; NÃO possuem ataque natural exclusivo nos pacotes infantis.
2. Wolf Pup possui ataque natural FCP, mas usa a mesma arte FCPSignatureWolf do Uivo Lunar: planejar mordida própria.
3. Wolf jovem tem SKILL-FCP_YOUNG_WOLF_ACTIVE (SUBSKILL-BITE vanilla) e SKILL-FCP_NATURAL_WOLF (subskill FCP). Possível sobreposição; demanda prova de ativação.
4. Mermaid jovem usa SUBSKILL-DELAY_ENEMY vanilla; Ent jovem usa SUBSKILL-CLAW_HIT vanilla. Nunca editar estas subskills globalmente por causa de um ícone.
5. SkillChildrenGrowUp é ícone nativo, não arquivo ausente em info.txt.
6. O Uivo Lunar adulto usa SUBSKILL-WAR_SHOUT, ação ofensiva de combate; não transformar em passiva.
7. Ícone racial, ícone da skill, ícone da subskill e TriggerIcon são quatro referências diferentes.

## Ordem de execução

1. Produzir arte original de mordida, evolução, defesa e controle que continue legível com 32px, sem poluição visual.
2. Piloto: Wolf Pup, registrar ícone distinto para FCP_NATURAL_WOLF e verificar ficha e batalha (sem alterar dano).
3. Mermaid Spawn e Ent Sapling: alterar somente evolução e identidade racial; não criar ataque novo.
4. Para skills que reutilizam subskills vanilla, criar namespace FCP antes de mudar o indicador de combate; não tocar na base.
5. Confirmar se GuarantedSkill define a ordem da UI; reordenar somente após evidência.
6. Teste na campanha descartável, confronto antes/depois de dano, tempo e efeitos; preservar os 55 arquivos originais.

## Arquivos desta entrega

- docs/FCP_SKILLS_MATRIX_3_PILOTS.csv — 26 habilidades com IDs, subskills, camadas, ícones e prioridade.
- docs/FCP_RACE_ICONS_3_PILOTS.csv — 9 entradas de ícone racial.
- docs/FCP_MATRIX_3_PILOTS.json — versão estruturada.
- Nenhum arquivo executável do mod nem save foi modificado.
