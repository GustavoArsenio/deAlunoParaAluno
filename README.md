# deAlunoParaAluno

Portfólio de estudos em C/C++ e Python com exemplos independentes organizados por diretórios temáticos. O foco é registrar o aprendizado; este repositório não é um produto executável nem uma biblioteca única. Os diretórios atuais refletem os temas e trabalhos de origem, por isso os exemplos permanecem em suas árvores próprias em vez de serem reunidos sob `src/`.

## Propósito

Este repositório contém exemplos de código C/C++ para fins educacionais, além de exercícios complementares em Python, abrangendo conceitos básicos, estruturas de dados e validações. O objetivo é documentar o processo de aprendizado, não fornecer um produto executável ou biblioteca pronta para uso.

## Mapa de navegação

Comece pelo tema e escolha um fonte individual. Não há um ponto de entrada global nem um build que reúna os exercícios.

- **ListaConcaternada/** - Exercícios sobre listas concatenadas e manipulação de ponteiros
  - `comandosNovos/` - Exemplos com macros e funções básicas
  - `Procurar valor/` - Busca em estruturas encadeadas

- **PercorrerMatriz/** - Percorrimento e operações com matrizes usando ponteiros

- **toUNASP/** - Exercícios de diversas categorias
  - `funcoes/` - Funções utilitárias (concatenação, ordenação, entrada/saída)
  - `login/` - Exemplos relacionados a autenticação
  - `GHS/Gravar/` - Gravação e manipulação de arquivos
  - `ValidarCPF/` - Exemplos relacionados à validação de CPF
  - `txt/` - Manipulação de arquivos de texto

- **Python/** - Exercícios complementares em Python (strings, estruturas de dados)

- **tests/** - Testes automatizados para dois fontes e uma verificação delimitada das fixtures

### Alvos cobertos por testes

| Alvo | Teste | O que o teste cobre |
| --- | --- | --- |
| `toUNASP/funcoes/ordenarValor.cpp` | `tests/test_ordenar_valor.py` | Compila com g++ e cobre busca de palavras e entrada vazia/EOF. |
| `toUNASP/ValidarCPF/CPF.c` | `tests/test_validar_cpf.py` | Compila como C99 com `gcc -Wall -Wextra -Werror` e cobre entradas sintéticas válidas e inválidas. |
| Dados sob `toUNASP/GHS/Gravar/arquivos/Clientes/` | `tests/test_client_fixtures_privacy.py` | Verifica padrões definidos de privacidade e marcadores sintéticos; não é um teste de compilação. |

Esses são os entry points com gates automatizados. Os demais exemplos, inclusive os fontes em `ListaConcaternada/`, `PercorrerMatriz/`, `toUNASP/login/`, `toUNASP/GHS/Gravar/`, `toUNASP/txt/` e `Python/`, não são validados pela suíte.

## Artefatos gerados

Os artefatos de build (`.exe`, `.o`, `.gch` e `gmon.out`) não são rastreados no estado atual deste branch e estão cobertos pelo `.gitignore` na raiz do repositório. Isso não implica que o histórico seja limpo; revisões anteriores podem conter esses arquivos. Arquivos binários presentes no disco local podem ter sido gerados em outro ambiente e não devem ser tratados como código-fonte canônico nem executados sem necessidade.

## Compilação e execução individual

Não há um sistema de build global. Cada exercício é independente e pode exigir pré-requisitos específicos:

1. Escolha um arquivo `.c` ou `.cpp` do diretório temático de interesse
2. Revise o código-fonte para identificar dependências (headers locais, bibliotecas específicas)
3. Compile individualmente com gcc/g++, ajustando include paths se necessário:

```bash
# Exemplo genérico (ajuste conforme o arquivo escolhido)
gcc -o exemplo exercicio.c -lm
./exemplo
```

**Importante**: Alguns exercícios podem conter erros intencionais ou não corrigidos, código específico de Windows/DOS (como `system("pause")` ou `conio.h`), ou depender de caminhos relativos. A compilação pode exigir adaptações para Linux/macOS.

Os diretórios `toUNASP/login/v1/`, `toUNASP/login/v2/` e `toUNASP/login/v3/`, `toUNASP/funcoes/`, `toUNASP/txt/` e `toUNASP/GHS/Gravar/` têm exemplos que usam arquivos ou caminhos relativos. Execute cada programa a partir do diretório esperado pelo próprio exemplo; mudar a pasta de trabalho pode alterar onde ele procura ou grava arquivos. Em `GHS/Gravar/`, há também caminhos no estilo Windows e dependências de plataforma, então a suíte atual não demonstra que esse programa executa em Linux.

## Testes automatizados

Os testes Python sob `tests/` exercitam os dois fontes listados acima e aplicam verificações específicas à árvore de fixtures. Execute a suíte completa com:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

Para rodar um teste isolado, use o padrão de descoberta por arquivo:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p 'test_ordenar_valor.py' -v
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p 'test_validar_cpf.py' -v
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -p 'test_client_fixtures_privacy.py' -v
```

- **Privacidade das fixtures** (`tests/test_client_fixtures_privacy.py`): verifica padrões e marcadores definidos em arquivos `.txt` sob o diretório de fixtures (ausência de e-mails, CPFs não sintéticos, presença de marcadores esperados). O teste valida os padrões especificados; ele não prova a ausência geral de todos os dados pessoais possíveis.
- **Regressão C++** (`tests/test_ordenar_valor.py`): compila `toUNASP/funcoes/ordenarValor.cpp` com g++ em um diretório temporário e cobre os cenários de busca (palavra encontrada e não encontrada) e entrada vazia/EOF. Os testes C++ pulam somente se g++ não estiver disponível; falhas de compilação são tratadas como erro, não como pulo.
- **Validador de CPF** (`tests/test_validar_cpf.py`): compila `toUNASP/ValidarCPF/CPF.c` em C99 com `gcc -Wall -Wextra -Werror` e testa entrada sintética válida, vetor independente de checksum, checksum inválido, sequência repetida, comprimentos incorretos, caracteres não numéricos, NUL embutido, buffer truncado e EOF. O teste pula somente se gcc não estiver disponível; falha de compilação é erro.

**Escopo limitado**: os testes de C/C++ compilam somente os dois fontes listados em diretórios temporários. A verificação de privacidade cobre somente os padrões definidos no teste. A suíte não estabelece que todos os exemplos didáticos compilam, funcionam ou estão livres de outros problemas.

## Limitações conhecidas

- **Estágios diferentes**: Os exercícios foram criados em momentos distintos e podem ter níveis de qualidade ou completude variados
- **Dependências de plataforma**: Código com chamadas específicas de Windows/DOS pode falhar em outros sistemas operacionais
- **Erros conhecidos**: Alguns exemplos podem conter problemas de sintaxe, boas práticas ou lógica que não foram corrigidos intencionalmente para preservar o contexto didático
- **Sem build global**: Não há um alvo único de compilação; cada exercício deve ser tratado individualmente

## Arquivo RAR preservado

O repositório contém um arquivo RAR que foi preservado sem inspeção do seu conteúdo. Não se afirma que ele contém código-fonte nem que é seguro para execução ou extração.

## Privacidade e fixtures

O teste de privacidade verifica padrões e marcadores definidos e passou na suíte local de 26/26. Ele não prova a ausência geral de todos os tipos de dados pessoais nas fixtures atuais ou históricas. No entanto:

- **Não copie valores das fixtures** para documentação, issues ou outros locais
- O histórico do Git pode conter revisões anteriores com dados diferentes; conteúdo atual limpo não garante limpeza do histórico
- Antes de republicar ou promover este repositório como portfólio público, é necessária revisão separada do histórico completo

## Dependências e CI

Este repositório não possui:
- Gerenciador global de dependências (npm, pip, etc.)
- Scripts de build unificados

Cada exercício deve ser avaliado e compilado individualmente conforme suas necessidades.

### Workflow mínimo de CI

O arquivo `.github/workflows/tests.yml` configura um workflow mínimo de GitHub Actions que roda nos eventos `push` e `pull_request`. Ele usa Python 3.10, exige `g++` e executa toda a suíte `unittest`, incluindo os testes de privacidade, regressão C++ e CPF. O runner Ubuntu também precisa de `gcc`; se um compilador estiver ausente, o teste correspondente falha em vez de ser ignorado.

O run 51623219094 do workflow concluiu com sucesso no HEAD `17fba5c9750a99c12f99faf544261077e3d5b5ce`, incluindo o job `unittest` com Python 3.10, verificação de `g++`/`gcc` e execução da suíte descrita acima. Essa evidência se limita ao workflow e aos arquivos cobertos por ele; não comprova compilação dos demais exemplos nem saneamento do histórico.

---

**Fontes consultadas para este README:**
- `readme.txt`
- `AGENTS.md`
- `tests/test_client_fixtures_privacy.py`
- `tests/test_ordenar_valor.py`
- `ListaConcaternada/comandosNovos/Aula75.c`
- `PercorrerMatriz/matriz.c`
- `toUNASP/funcoes/codigo.h`
- `toUNASP/ValidarCPF/CPF.c`
- Estrutura de diretórios (listagem de arquivos)
