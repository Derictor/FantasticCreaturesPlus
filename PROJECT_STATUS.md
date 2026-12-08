# Estado do projeto — FantasticCreaturesPlus

Data da revisão: 2026-12-08

## ANTES
Oito criaturas em três fases e 64 linhagens mestiças, mas 24 retratos apontavam a nomes intermediários FCP*Map*. Animação 3D própria ainda não existe.

## AGORA
Checkpoint remoto de 273 arquivos; 24 fases ligadas diretamente a prefabs nativos e mais 23 aliases convertidos a modelos nativos reais. Todas as 209 imagens e os 28 XMLs passaram na auditoria estática; restam 2 usos de Snake2 encontrados somente no pacote de prefabs.

## DEPOIS
Validar primeiro Lobo Lunar e Basilisco dentro de uma campanha de teste, em repouso e andando; comprovar Snake2; depois produzir rig e modelos originais para cada espécie/estágio.

## Regras permanentes
- Preservar saves; testar só em campanha descartável.
- Antes de editar: fazer inventário, conferir diferença com o checkpoint e guardar backup.
- Depois de editar: verificar XML, caminhos, modelos, imagens, conteúdo versionado e logs.
- Alterações de mapa 3D = repouso, movimento e reações; habilidades/som de combate = interface de cartas.
- Publicar mudanças em branches experimentais primeiro, nunca afirmar integração in-game sem teste real.
- Encerrar Thea 2 após os testes, deixando o executável fechado.

## Prova de carregamento 08/12/2026
- Teste de menu com o conjunto de mods ativo: sem erros após a correção da Forja Viva. Isso não prova Idle/Walk de qualquer espécie; a avaliação de Lobo Lunar e Basilisco continua pendente.


## Balanceamento dos eventos e cartas iniciais — 2026-12-08
### ANTES
Os primeiros 16 encontros de criatura (oito adultos e oito filhotes) não possuíam filtro de raridade/turno no NodeStarting. Não havia cartas iniciais de criatura.
### AGORA (candidato)
- 16 encontros passaram a exigir turno mínimo por espécie; chance adicional de 10% (adultos) ou 17% (filhotes) quando a elegibilidade é avaliada. Os grupos ainda dependem da distribuição natural do mapa; o limite é início de elegibilidade, nunca garantia de chegada.
- Oito cartas de início para filhotes, domínio individual e custos entre 2 e 4 pontos. Os adultos continuam na exploração.
- Script novo: Scripts/FCP_EncounterRarity.cs. Cartas: DB/DATABASE_TRAIT_CARDS_FCP.xml. Localizações PT-BR nos DES_FCP_START_*.
### DEPOIS
Comprovar que encontros aparecem após o mínimo e continuam possíveis; checar que não se repetem infinitamente por recarregamento; testar as oito cartas no menu de cada deus, gravidez/crescimento e in-game com save descartável.


### Revisão das cartas originais na tela de seleção (08/12/2026)
- Encontradas 16 cartas originais em DB/TraitCards.xml, inclusive filhotes de custo 1; corrigidas todas elas, com nome PT-BR, ilustração própria, domínios específicos e custos entre 2 e 6.
- Removidas oito cartas criadas em duplicidade, incluindo a declaração extra no info.txt e chaves DES redundantes.
- UnlockCost dos quatro personagens principais ajustado para 1 a 2, considerando o saldo de 2 God Points observado.
- Próxima verificação: mostrar na UI e testar escolhas sem criar save.
