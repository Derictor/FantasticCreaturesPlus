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
