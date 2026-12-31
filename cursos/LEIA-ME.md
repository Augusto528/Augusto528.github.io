# Cursos do app UFES

O app baixa daqui só o arquivo do curso que a pessoa escolhe. Um arquivo por curso e por PPC.

- `index.json`: lista de cursos. Cada PPC tem `arquivo` e `desde` (primeiro ano de entrada que segue aquele PPC). O app escolhe o PPC pelo ano de entrada da pessoa.
- `<curso>-<ppc>.json`: a matriz do curso.

## Formato do arquivo do curso (formato 1)

| Campo | O que é |
|---|---|
| `id` | igual ao nome do arquivo sem `.json` |
| `curso`, `campus`, `ppc` | textos mostrados no app |
| `fonte` | de onde vieram os dados (link do PPC no site da UFES) |
| `revisor` | aluno de confiança que confere as correções deste curso |
| `conferidoEm` | data (AAAA-MM-DD) da última conferência feita por alunos; vazio = ainda não conferido |
| `horas.optativas` | horas de optativas exigidas pelo PPC |
| `horas.complementares`, `horas.maximoPorEixo` | atividades complementares: mínimo e teto por eixo |
| `semestres.minimo`, `semestres.maximo` | duração do curso (0 se não souber) |
| `linhas` | ênfases das optativas: sigla → nome (pode ficar `{}`) |
| `disciplinas` | uma linha por disciplina (abaixo) |
| `complementares` | tabela de atividades complementares: `codigo`, `nome`, `ch`, `eixo` (ENSINO, PESQUISA, EXTENSAO ou OUTROS); pode ficar `[]` |

Cada disciplina: `codigo`, `nome`, `creditos`, `ch` (carga horária), `periodo` (0 para optativa), `optativa`, `linhas` (siglas), `pre` (pré-requisitos, pelo **nome exato** de outra disciplina do arquivo) e `co` (co-requisitos, idem).

## Central de dados (`../central.html`)

Página para editar cursos e calendário sem mexer no JSON: formulários com exemplos do próprio curso, validação igual à do CI e botão que abre o PR (precisa de um token do GitHub colado na página, que fica só na aba). O que veio do PPC fica separado do que foi mexido depois, por curso, com estes campos extras (o app ignora):

- `origem` em disciplina/atividade: ausente = veio do PPC; `"adicionada"` = acrescentada depois; `"editada"` = alterada depois, com `original` guardando os valores do PPC.
- `removidas` (`disciplinas`, `complementares`): itens do PPC apagados depois, com os valores originais (dá para restaurar).
- Voltar uma edição ao valor do PPC tira a marca `editada` sozinho.

## Adicionar um curso

1. Copie um arquivo existente, troque os dados pelos do PPC e salve como `<curso>-<ppc>.json`.
2. Acrescente o curso (ou o PPC novo) no `index.json`.
3. Abra um PR. O workflow "Validar cursos" confere o arquivo (campos, nomes dos pré-requisitos, códigos repetidos).

## Correções ("Algo errado aqui?")

O botão no app abre uma issue com o formulário de correção já preenchido. O revisor do curso confere com o PPC, corrige o arquivo num PR e, ao juntar, atualiza `conferidoEm`. No app, a pessoa recebe a correção em Ajustes › Seu curso › Buscar correções do curso.

## Calendário acadêmico (`../calendario.json`)

O app baixa `calendario.json` (no máximo uma vez por dia) e guarda uma cópia; sem internet usa a cópia, e sem ela as datas que vêm no app. Para a UFES mudar uma data, basta um PR editando este arquivo, sem versão nova do app. Só vale o que está em documento oficial da UFES (`fonte`).

- `formato`: 1. `atualizado`: data da última edição.
- `semestres`: `nome` ("2027/1"), `inicio`, `fim` (AAAA-MM-DD).
- `eventos`: `inicio`, `fim` (opcional, igual ao início), `nome`, `tipo` (`SEMESTRE`, `PRAZO`, `PROVAS`, `FERIADO` ou `RECESSO`) e `fonte`. Prazos com "matrícula" ou "trancamento" no nome geram avisos na tela inicial.
- O workflow "Validar calendário" confere o arquivo no PR. Se mudar as datas embutidas no app, atualize também `app/src/test/resources/calendario.json` do app (o teste compara).
