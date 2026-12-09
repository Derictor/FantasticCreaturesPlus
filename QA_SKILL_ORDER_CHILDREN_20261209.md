# Fantastic Creatures Plus — piloto de prioridade visual dos ataques naturais

## ANTES

Na campanha de QA, os ataques naturais de **Mermaid Spawn**, **Wolf Pup** e **Ent Sapling** não eram imediatamente visíveis na lista de habilidades. Foi necessário avançar até a terceira página para encontrar os ataques FCP no caso da Sereia e do Ent.

Em `DB/SkillPacks.xml`, os três pacotes de filhote declaravam o ataque natural **depois** das habilidades de crescimento e amadurecimento. Essa é a ordem do XML, e não necessariamente a ordem da interface do Thea 2.

A inspeção dos arquivos `DB/Creatures.xml` e `DB/Races.xml` demonstrou que os três filhotes usam seus próprios `NaturalSkills = SKILL_PACK-FCP_CHILD_*`. Não há referência direta a Golemancer, Sandman, Vampiros ou Pugilista nessas entradas. Isso **não comprova** a origem das habilidades genéricas que aparecem na ficha — o jogo pode combinar outras fontes.

## AGORA — mudança isolada, não instalada

Branch: `experiment/child-natural-skill-order-20261209`.

O arquivo `DB/SkillPacks.xml` foi modificado **somente** para colocar a habilidade natural na primeira posição dos seguintes pacotes:

| Pacote | Antes | Depois |
|---|---|---|
| `SKILL_PACK-FCP_CHILD_MERMAID` | Crescimento → Amadurecimento → Golpe de Cauda | **Golpe de Cauda** → Crescimento → Amadurecimento |
| `SKILL_PACK-FCP_CHILD_WOLF` | Crescimento → Amadurecimento → Mordida Natural | **Mordida Natural** → Crescimento → Amadurecimento |
| `SKILL_PACK-FCP_CHILD_ENT` | Crescimento → Amadurecimento → Golpe de Galho | **Golpe de Galho** → Crescimento → Amadurecimento |

O script de validação conferiu as três sequências e restaurou logicamente as sequências originais, obtendo o **mesmo arquivo byte a byte**. Isso comprova que nenhuma fórmula, chance, alvo, custo, atributo, filtro, raridade, skill ou subskill foi modificada.

**Importante:** o teste em jogo não foi executado nesta branch. A instalação atual conserva a candidata anterior que já mostrou Golpe de Cauda e Golpe de Galho na ficha.

## DEPOIS — teste A/B obrigatório

1. Quando o Thea 2 e a área de trabalho estiverem disponíveis sem interromper outros trabalhos, preservar hash dos saves e criar backup do `SkillPacks.xml`.
2. Executar duas campanhas *novas e descartáveis* com os mesmos filhotes: uma com o XML anterior e outra com esta branch, mantendo iguais todos os demais mods.
3. Registrar imagens da primeira, segunda e terceira página das habilidades. Confirmar se o ataque mudou de página ou se a UI usa uma classificação interna independente do XML.
4. Caso a ordem do XML não mude a UI, **restaurar o arquivo** e investigar a lógica de ordenação no cliente Unity. Não reordenar outros 21 pacotes às cegas.
5. Se funcionar, estender à raça, habilidade assinatura e evolução das demais fases, sempre respeitando a diferença entre ícones de raça, skill, subskill e gatilho de combate.
6. Concluir o teste das duas habilidades em batalhas por cartas reais, e depois avaliar a aparência dos modelos de Lobo e Cobra no mapa.

## Estado e limites

- Esta branch está **separada** da branch de ataques naturais já instalada, mantendo os dois ícones novos e os ataques publicados.
- Os saves originais e os sete espaços dos deuses não foram modificados.
- Esta entrega melhora a **sequência declarada no XML** e fornece uma hipótese testável para a interface; não afirma ter corrigido a paginação real do jogo.
