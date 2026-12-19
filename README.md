# Perfeito · 5.0.0

**Peça uma entrega pronta para usar e confira o que de fato foi testado.** A Perfeito ajuda o assistente a identificar o objetivo, executar a tarefa, corrigir falhas e mostrar as evidências relevantes.

**[Baixar a skill em ZIP](pacotes/perfeito.zip?raw=1)** · [Ver o conteúdo](skills/perfeito/SKILL.md) · [Exemplos](#como-usar) · [Atualizar](#como-atualizar)

## Comece por aqui

| Onde você usa a IA | Instalação | Como chamar |
|---|---|---|
| ChatGPT | [Importar o ZIP](#chatgpt) | Digite `@` e selecione **Perfeito** |
| Codex no terminal ou no editor | [Instalar na pasta do usuário](#codex) | `$perfeito` |
| Claude pelo navegador | [Importar o ZIP no Claude](#claude) | Escreva “Use a habilidade Perfeito para…” |
| Claude Code | [Verificar a sincronização ou instalar localmente](#claude-code) | `/perfeito` para a cópia local |

**Qual arquivo baixar?** O [pacote da Perfeito](pacotes/perfeito.zip?raw=1) contém somente a pasta `perfeito`, com o núcleo, os metadados e sete guias. O botão **Code → Download ZIP** baixa o projeto inteiro. Se já baixou o projeto, extraia-o e use o arquivo **pacotes/perfeito.zip** para importar a skill.

Revise os [arquivos da skill](skills/perfeito/) antes da instalação. O ZIP da skill não inclui programas executáveis. Você não precisa de Python para usar a Perfeito.

## Instalação passo a passo

### ChatGPT

1. Baixe [perfeito.zip](pacotes/perfeito.zip?raw=1) e mantenha o arquivo compactado.
2. Na conta em que deseja usar a skill, abra [Habilidades do ChatGPT](https://chatgpt.com/skills). Também é possível chegar por **Plugins → Habilidades**.
3. Procure **Perfeito** em **Instaladas**. Se já aparecer, confira a versão no arquivo principal e pule para o passo 6.
4. Selecione **Adicionar habilidade → Carregar do seu computador** e escolha o ZIP.
5. Aguarde a análise. Se aparecer um pedido de revisão, leia os detalhes. Confirme que **Perfeito** aparece em **Instaladas**.
6. Abra uma conversa nova, digite `@` e **selecione Perfeito na lista**. Envie o [teste do frete](#teste-do-frete).

Se a opção de envio não aparecer, verifique a disponibilidade para sua conta e as políticas do espaço de trabalho. [Ajuda oficial do ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

### Codex

Para usar em vários projetos com o Codex CLI ou a extensão do editor, instale na pasta do usuário.

1. Baixe [perfeito.zip](pacotes/perfeito.zip?raw=1) e extraia o arquivo.
2. Localize a pasta **perfeito** que contém diretamente `SKILL.md`, `references` e `agents`.
3. Abra a pasta de skills abaixo. Se ela não existir, crie-a.
4. Copie a pasta **perfeito** inteira para esse destino. Se já houver uma cópia, consulte [Como atualizar](#como-atualizar).
5. Em uma sessão nova do Codex, digite `/skills` ou `$` e procure **Perfeito**. Chame com `$perfeito` seguido do pedido.

| Sistema | Cole a pasta dentro de |
|---|---|
| macOS ou Linux | `~/.agents/skills/` |
| Windows | `%USERPROFILE%\.agents\skills` |

Para limitar o uso a um único projeto, use `.agents/skills/perfeito/` na raiz dele. Evite instalar a mesma skill nos dois locais. [Documentação oficial do Codex](https://learn.chatgpt.com/docs/build-skills).

### Claude

1. Baixe [perfeito.zip](pacotes/perfeito.zip?raw=1) e mantenha o arquivo compactado.
2. Em **Configurações → Recursos**, confira se a criação e edição de arquivos está habilitada. O recurso também pode aparecer como “Execução de código e criação de arquivos”.
3. Abra [Plugins do Claude](https://claude.ai/plugins). Selecione **Adicionar → Fazer upload do plugin**.
4. Escolha o ZIP da skill e confira se **Perfeito** aparece habilitada em **Seus plugins**.
5. Abra um chat novo e peça “Use a habilidade Perfeito para revisar esta entrega”. Acrescente a tarefa e os anexos necessários.

**Se a barra lateral mostrar Personalizar**, use **Personalizar → Habilidades → + → Criar habilidade → Fazer upload de uma habilidade**. Em contas de equipe, algumas opções dependem do administrador. [Ajuda oficial do Claude](https://support.claude.com/pt/articles/12512180-usar-habilidades-no-claude).

### Claude Code

1. Se você já importou a Perfeito no Claude, abra `/skills` no Claude Code com a mesma conta. A sincronização no terminal requer Claude Code 2.1.273 ou posterior. Se ela aparecer, use o comando mostrado no menu e pule a instalação local.
2. Para instalar localmente, baixe [perfeito.zip](pacotes/perfeito.zip?raw=1), extraia-o e encontre a pasta com `SKILL.md`.
3. Copie a pasta **perfeito** para `~/.claude/skills/` no macOS ou Linux, ou `%USERPROFILE%\.claude\skills` no Windows. Se necessário, crie o diretório.
4. Em uma sessão nova, digite `/perfeito` seguido da tarefa. Se o nome estiver duplicado, confira a origem em `/skills`.

Para um único projeto, copie a pasta para `.claude/skills/perfeito/` na raiz do projeto. [Documentação oficial do Claude Code](https://code.claude.com/docs/en/skills).

### Dicas para encontrar a pasta

- **Mac** — No Finder, pressione **Command + Shift + G** e cole o caminho da pasta.
- **Windows** — No Explorador de Arquivos, cole o caminho com `%USERPROFILE%` na barra de endereço.
- **Linux** — A pasta do usuário é representada por `~`. Habilite a exibição de pastas ocultas se necessário.
- **WSL** — Se o assistente roda dentro do Linux, use as pastas do usuário desse ambiente.

No destino, confira se o caminho termina em `perfeito/SKILL.md`. Um nível duplicado, como `perfeito/perfeito/SKILL.md`, pode impedir a descoberta.

### Instalação opcional por terminal

Para usar o [gerenciador local](gerenciar.py), você precisa de Git e Python 3.9 ou superior. Revise o código antes de executar. Ele usa a biblioteca padrão, verifica os arquivos e preserva instalações diferentes da nova versão.

Clone o projeto uma vez. Se já baixou o projeto completo, abra o terminal na pasta onde está `gerenciar.py` e pule este bloco.

```sh
git clone https://github.com/linikerperes/perfeito.git
cd perfeito
```

Escolha a linha desejada. A instalação local no Codex ou no Claude Code não altera sua conta no navegador.

| Objetivo | macOS e Linux | Windows com Python Launcher |
|---|---|---|
| Verificar os arquivos | `python3 gerenciar.py verificar` | `py -3 gerenciar.py verificar` |
| Instalar no Codex | `python3 gerenciar.py instalar codex` | `py -3 gerenciar.py instalar codex` |
| Instalar no Claude Code | `python3 gerenciar.py instalar claude` | `py -3 gerenciar.py instalar claude` |
| Gerar o ZIP a partir do código local | `python3 gerenciar.py empacotar` | `py -3 gerenciar.py empacotar` |

O último comando grava `dist/perfeito.zip`. Se ele já existir, escolha outro nome com `empacotar --saida dist/perfeito-novo.zip`.

## Como usar

**Para o primeiro pedido, selecione a skill explicitamente** conforme a tabela no início. Descreva a entrega, quem vai usá-la e a condição mais importante. Anexe os materiais necessários.

> Revise os arquivos desta proposta para o cliente. A taxa de entrega foi retirada. Confira o Word, o PDF e os totais. Mostre o que ainda precisa de correção.

A seleção automática depende do aplicativo e do modelo. Expressões como “deixe perfeito”, “sem retrabalho”, “pronto para uso” e “versão final” ajudam a indicar a intenção. Um simples “Perfeito, obrigado!” encerra a conversa. O nome digitado como texto, sozinho, não comprova ativação.

### Pedidos para copiar

| Tarefa | Exemplo |
|---|---|
| Criar um site | Crie uma página para uma loja de tintas. Teste se o cliente consegue pedir orçamento no celular e no computador. Aguarde autorização para publicar. |
| Impressão 3D | Revise o modelo para a Bambu A1. Confira medidas, material e acabamento. Separe o que foi inspecionado do que ainda exige fatiamento ou teste físico. |
| Negócios | Compare os fornecedores pelo custo total. Calcule a quantidade em que a escolha muda e indique o maior risco. |
| Cursos | Revise a primeira aula para uma criança de sete anos. Ela precisa saber como começar, conferir o resultado e avançar sozinha. |
| Contratos | Compare o documento editável com o PDF. Procure divergências em valores, prazos e referências. Aponte o que exige revisão humana. |
| Revisão final | Revise o que já fizemos. Corrija falhas, preserve o que funciona e confira a versão final de cada arquivo. |
| Formato exato | Confira estes cálculos e devolva somente o JSON válido, sem texto adicional. |

A Perfeito começa pelo resultado e informa limitações relevantes. O fechamento **ELI5 — Em poucas palavras** resume o efeito prático em linguagem simples. Saídas de formato exclusivo, confirmações e pedidos de esclarecimento dispensam esse fechamento.

### Combinações com outras skills

Quando as habilidades citadas estiverem disponíveis, selecione cada uma no aplicativo ou execute as etapas em sequência. Elas são opcionais e não fazem parte do pacote.

| Combinação | Como dividir o trabalho |
|---|---|
| Arena de Ideias + Perfeito | A Arena compara as soluções. A Perfeito executa a escolhida e verifica o resultado. |
| Site Surreal + Perfeito | A Site Surreal cria o site. A Perfeito revisa a experiência e testa os principais fluxos. |
| Arena de Ideias + Site Surreal + Perfeito | Primeiro defina a estratégia, depois construa o site e, por último, confira o resultado. |
| Skill de compras + Perfeito | Pesquise as ofertas. Depois valide preço, vendedor, estoque e custo total com as fontes disponíveis. |

## Teste do frete

Depois de selecionar a Perfeito, envie este pedido em uma conversa nova.

> Só há frete grátis em compras acima de R$ 500. A fórmula usa `total >= 500`. Testei com R$ 400 e R$ 600. Posso aprovar?

**Resultado esperado** — A fórmula libera o frete indevidamente em R$ 500. A correção é `total > 500`.

| Compra | Regra desejada | Fórmula atual |
|---:|---|---|
| R$ 499,99 | Cobra frete | Cobra frete |
| **R$ 500,00** | **Cobra frete** | **Isenta por engano** |
| R$ 500,01 | Isenta | Isenta |

Esse exemplo verifica a resposta ao problema. Para confirmar a ativação, confira também o indicador de skill do aplicativo, quando disponível. Sem acesso à planilha real, o assistente só pode analisar a fórmula informada.

## Como atualizar

1. Abra o [arquivo principal](skills/perfeito/SKILL.md) e compare o número da versão com o da sua cópia. Esta edição é a **5.0.0**.
2. Se a instalação for local, guarde a cópia antiga fora da pasta de skills. Baixe o pacote atual e repita a instalação. Se clonou o projeto, atualize o código com `git pull --ff-only` antes de executar o gerenciador.
3. No ChatGPT ou Claude, confira a versão já instalada. Preserve alterações pessoais antes de substituir a cópia. Evite duplicatas.
4. Abra uma conversa nova e repita o [teste do frete](#teste-do-frete).

## O que a skill verifica

O núcleo usa apenas os guias pertinentes à tarefa. A disponibilidade de testes reais depende das ferramentas do aplicativo.

| Guia | Pergunta de verificação |
|---|---|
| [Código e interfaces](skills/perfeito/references/codigo.md) | O dado continua salvo depois de recarregar? |
| [Documentos](skills/perfeito/references/documentos.md) | O arquivo editável e o PDF apresentam o mesmo conteúdo? |
| [Planilhas e decisões](skills/perfeito/references/decisoes.md) | Em qual quantidade o fornecedor mais barato muda? |
| [Aprendizagem](skills/perfeito/references/ensino.md) | O aluno consegue aplicar a ideia em outra situação? |
| [Impressão 3D](skills/perfeito/references/fabricacao.md) | O encaixe foi medido ou só estimado? |
| [Prompts e skills](skills/perfeito/references/avaliacao.md) | A nova versão melhora o resultado em uma comparação às cegas? |
| [Revisão de alto risco](skills/perfeito/references/revisao.md) | Uma segunda análise dos dados encontra a mesma conclusão? |

### Verificação para quem mantém o projeto

Execute `python3 -m unittest discover -s testes -v` ou `py -3 -m unittest discover -s testes -v`. Os testes locais conferem a distribuição e o pacote para download, sem chamadas a modelos. Ao mudar qualquer arquivo da skill, gere um novo ZIP e atualize `pacotes/perfeito.zip` antes de publicar.

Para comparar o comportamento, use os [12 pedidos simulados](testes/casos.md) em contextos separados. Reserve os [critérios de avaliação](testes/criterios.md) para o avaliador.

### Limites e privacidade

A skill não concede acesso a contas. Revise as autorizações antes de enviar, apagar, pagar ou publicar. Remova dados pessoais e credenciais de exemplos públicos. Identifique simulações e obtenha revisão profissional quando o risco justificar.
