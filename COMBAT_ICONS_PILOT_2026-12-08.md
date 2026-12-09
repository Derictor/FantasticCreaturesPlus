# Fantastic Creatures Plus — símbolos dos ataques naturais

## ANTES

Durante uma batalha real contra javalis, as cartas de Mermaid Spawn e Wolf Pup apresentaram símbolos genéricos do sistema de combate do Thea 2. As ilustrações dos personagens e das habilidades assinatura eram personalizadas, mas os indicadores de ataque ainda tinham a mesma aparência do jogo-base.

A auditoria dos arquivos demonstrou:
- As **87 referências a habilidades FCP** examinadas possuem ícones registrados (nenhum `IconName="FCP..."` ausente).
- Seis ataques naturais FCP usam `ShortInfo.TriggerIcon="TAG-TRIGGER_DO_ATTACK_MELEE"`: Grifo, Kirin, Fênix, Unicórnio, Basilisco e Lobo Lunar.
- Mermaid Spawn e Ent Sapling não têm uma habilidade natural de ataque própria nos respectivos `SKILL_PACK-FCP_CHILD_*`; esses personagens usam opções básicas do sistema. Isso exige uma intervenção distinta, caso se deseje personalizar o ataque sem mudar as regras.
- A estrutura `DBDef.SubSkillShortInfo.triggerTypeIcon` foi verificada na DLL do jogo e tem tipo `DBDef.Tag`. O elemento visual é diferente da propriedade `DescriptionInfo.IconName` da habilidade.

## AGORA — candidato experimental (não instalado)

Branch: `feature/combat-icon-tags-pilot-20261208`.

Foi adicionado `DB/CombatIconTags.xml` com **seis TAGs exclusivos do FCP**, cada um apontando para a arte de assinatura já existente da respectiva espécie. O manifesto `info.txt` declara o novo arquivo.

Somente o `TriggerIcon` dos seis subskills `FCP_NATURAL_*` foi alterado em `DB/BeastAttacks.xml`. Foram preservados integralmente:
- `DamageIcon` e `TargetIcon`;
- `Trigger`, `Activation`, `Targets`, `ChallengeType`;
- animação, som, tempo, atributos, multiplicadores e níveis;
- crescimento e progressão dos personagens.

**Limitação artística:** este é um piloto de integração que reaproveita os oito ícones assinatura existentes, não uma coleção final de seis ilustrações de ataque. Isso melhora a identidade por espécie, mas algumas habilidades ainda podem compartilhar a mesma arte. É necessário testar se o cliente Unity realmente usa a TAG personalizada no painel.

## DEPOIS — critérios de aprovação

1. **Não instalar** enquanto o Thea 2 estiver aberto; preservar a partida atual.
2. Quando o jogo estiver fechado, copiar para a pasta do mod os três arquivos alterados, com backup e comparação de hash.
3. Iniciar apenas a campanha descartável QAMODS20261208. Verificar o ataque natural do Wolf Pup e outro espécime FCP; comparar o símbolo de ataque com a captura anterior.
4. Confirmar que `GameLog.txt` carrega sem erros; comparar dano, alvos e tempos com o estado anterior.
5. Se a TAG não afetar o símbolo visual, restaurar o backup e investigar o componente UI que controla `triggerTypeIcon`; não modificar `TAG-TRIGGER_DO_ATTACK_MELEE` nativo globalmente.
6. Após validar o mecanismo, criar **arte exclusiva de ataque** distinta das imagens assinatura (mordida do lobo, bicada/garras do grifo, investida do Kirin, golpe ígneo da Fênix, investida do Unicórnio e presa do Basilisco).
7. Só então estender a jovens, filhotes e habilidades especiais; estudar separadamente Mermaid Spawn e Ent Sapling sem alterar combate silenciosamente.

Nenhum deus novo, slot inicial, save, chance de evento ou balanceamento foi modificado.
