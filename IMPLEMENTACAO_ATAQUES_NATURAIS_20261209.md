# Fantastic Creatures Plus — Ataques naturais de todas as oito espécies

**Lote experimental:** `feature/all-species-natural-attacks-20261209`.

## ANTES

O FCP tinha 8 espécies × 3 fases de vida (24 pacotes). Seis espécies — Grifo, Kirin, Fênix, Unicórnio, Basilisco e Lobo Lunar — já tinham seus ataques naturais definidos nas três fases. **Sereia e Ent não tinham ataque natural próprio em nenhuma das três fases**, mesmo possuindo passivas e habilidades de evolução.

Não bastava alterar os símbolos: faltavam dois pares de `SKILL`/`SUBSKILL` com ação real de combate e seis referências nos pacotes de skills.

## AGORA — candidato instalado em teste

- `SKILL-FCP_NATURAL_MERMAID`: **Golpe de Cauda**, subskill físico de ataque corpo a corpo, alvo único na linha de frente; dano escalonado por **Misticismo**, seguindo o precedente já utilizado no ataque natural da Fênix.
- `SKILL-FCP_NATURAL_ENT`: **Golpe de Galho**, subskill físico de ataque corpo a corpo, alvo único na linha de frente; dano escalonado por **Força**.
- Os dois ataques seguem os mesmos seis níveis de multiplicadores já usados nos ataques naturais existentes: 0 / 0,67 / 0,8 / 0,94 / 1,1 / 1,25. Não alteramos o dano de nenhuma habilidade que já existia.
- Seis pacotes receberam referências: criança, jovem e adulto da Sereia e do Ent. Resultado do teste de regressão: **24/24 pacotes com exatamente um `SKILL-FCP_NATURAL_*`**.
- Mantidas as habilidades de crescimento e evolução existentes nas fases de filhote/jovem; os adultos mantêm suas habilidades assinatura e passivas, de forma que as habilidades desbloqueadas ainda diferem com a idade.
- Dois ícones diferentes das artes assinatura, `FCPNaturalMermaid` e `FCPNaturalEnt`, com 128 × 128 px, foram criados em `Images/Icons/Skills/`. São uma primeira iteração visual para testar no motor; ainda precisam ser avaliados em escala de 32px e comparados com o estilo final desejado.
- Os novos nomes e descrições foram registrados na biblioteca de localização já existente.
- Os modelos 3D **não foram alterados**.

### Salvaguardas

- A correção foi desenvolvida em worktree Git separado, sem sobrepor o piloto anterior de `ShortInfo.TriggerIcon`, que permanece não testado.
- O instalador preservou backups dos cinco arquivos XML/manifesto originais, gerou registro SHA-256 e um script `RESTORE_FCP_NATURAL_ATTACKS.py` que só restaura quando os arquivos ainda têm o hash esperado.
- Não houve modificação de arquivos de save.
- `tools/test_all_24_natural_attacks.py` passou nos testes: oito espécies, três estágios, referências de skill/subskill, ícones existentes, efeitos de dano físicos, multiplicadores e localização.

## DEPOIS

1. Validar se o jogo chega ao menu com os dois novos ataques carregados; separar avisos de reconstrução de cache de erros genuínos.
2. Abrir **somente a campanha QA descartável** e verificar o ataque na ficha de Mermaid Spawn. Se não surgir num save já criado, testar em campanha QA nova para diferenciar a geração de habilidades da persistência no save.
3. Confirmar que a Sereia jovem e adulta têm Golpe de Cauda além das habilidades próprias de cada estágio; repetir com o Ent.
4. Testar a habilidade numa batalha por cartas e comparar o dano físico, alvos, efeitos e tempo, respeitando as regras do jogo.
5. Avaliar os dois ícones a 32/64/128 px, refinar se necessário, e então separar o ícone de ataque do `ShortInfo.TriggerIcon` dentro de um piloto comprovado.
6. Só após o lote funcional e visual, validar modelos do mundo: **Wolf1/Wolf2/Wolf3** para Lobo Lunar; **Snake/Snake2/SnakeRoyal** para Basilisco. São referências nativas e não confirmação de animação/visibilidade em partida. Manter modelo nativo se atender, alterar apenas com ganhos comprovados.
7. Expandir refinamentos de raça/profissão e ícones dos mods Golemancer, Vampiros, Sandman e Pugilista em lotes separados.

**Critério de aprovação:** não confundir carregamento sem erro com prova de habilidade funcional em combate. Não mesclar na `main` antes dos testes em jogo.
