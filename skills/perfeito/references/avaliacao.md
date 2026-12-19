# Avaliação de prompts e skills

- **Prompts e skills** — Teste pedidos típicos e ambíguos em contextos separados, sem expor o gabarito. Inclua um caso parecido que não deveria ativar a skill. Diferencie comportamento observado de ativação comprovada.
- **Comparação de prompts e skills** — Use os mesmos casos, modelo e ferramentas. Mostre as respostas ao avaliador sem identificar autor ou versão. Alterne a ordem. Compare acertos de primeira, retrabalho, tempo e tokens quando mensuráveis. Separe falhas críticas. Sem testes, declare a avaliação conceitual.

## Procedimento de avaliação

1. Escreva pedidos realistas e defina os critérios antes da execução. Separe os critérios das entradas do agente. Cubra invocação explícita, intenção implícita, ambiguidade e casos semelhantes fora do escopo.
2. Compare duas versões em condições equivalentes, sem revelar rótulos ao avaliador. Não trate sessões do mesmo histórico como contextos independentes.
3. Use “passou”, “falhou” ou “não verificado” por caso. Se o ambiente não mostrar qual skill foi selecionada, limite a conclusão à resposta observada.
4. Registre o denominador, as repetições, o tempo e os pedidos de correção que puder medir. Uma pergunta indispensável não é retrabalho. Não estime economia de tokens sem medição.
5. Examine os erros de alto impacto à parte. Refaça os casos afetados e acrescente uma variação após cada correção.

Se estiver avaliando esta própria skill, encerre no resultado dos casos. Não inicie um novo ciclo de avaliação dentro de cada caso.
