# Fantastic Creatures Plus — Auditoria de encontros e raridade

## ANTES
- 172 aventuras registradas em Events.xml.
- As 8 criaturas adultas (IDs 1–8) e os 8 filhotes (IDs 9–16) possuíam filtros de turno e probabilidade.
- Os 8 jovens (IDs 25–32) não possuíam filtros no NodeStarting e poderiam participar da distribuição do mundo desde muito cedo.
- Eventos de nascimento e crescimento são processos diferentes de encontros selvagens; não devem ser bloqueados por um sorteio global.

## AGORA — fix/young-encounters-rarity-20261208
- Corrigidos exatamente oito eventos jovens, mantendo seus desafios, recompensas, IDs e nomes.
- A jovem precisa atingir o turno mínimo da espécie e passar na chance condicional de 10% (reaproveita FRA_FCP_RareAdult).
- Turnos jovens: Grifo 24, Kirin 25, Sereia 22, Fênix 29, Unicórnio 24, Ent 21, Basilisco 23, Lobo Lunar 20.
- 24/24 encontros selvagens agora possuem filtro de raridade; 8 adultos 10%, 8 jovens 10%, 8 filhotes 17%.
- Todos os 172 eventos continuam cadastrados; nenhum deus novo ou slot de cartas alterado.
- Backup do Events.xml preservado no laboratório local.
- Validação estrutural XML concluída e branch enviada ao GitHub; conclusão de testes de execução do jogo deve ser registrada separadamente.

## DEPOIS — testes e evolução
1. Teste real de menu com log limpo; depois campanha nova e descartável, nunca abrir save importante.
2. Acompanhar 50+ turnos em partidas de teste para verificar ritmo real. As porcentagens se aplicam a avaliações elegíveis, não necessariamente a cada dia.
3. Verificar repetição de encontro e recrutamento para a mesma espécie. Definir limites por espécie ou temporada apenas após verificar como o gerador do jogo reavalia filtros.
4. Validar coop, recrutamento do adulto, filhote e jovem, e progressão de nascimento/crescimento que usa outros eventos.
5. Após balanceamento, prosseguir com representação 3D dos grupos no mapa: Idle, Walk, reação; não animar batalhas de cartas no mapa.

## Regras permanentes
- Registro Antes → Agora → Depois em cada lote.
- Mod principal continua preservado; usar branch de teste até a conclusão do playtest.
- O sorteio continua imprevisível; turno mínimo não é uma data garantida.
