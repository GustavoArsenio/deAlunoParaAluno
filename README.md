# deAlunoParaAluno

Portfólio de estudos em C/C++ com exercícios didáticos organizados por diretórios temáticos.

## Propósito

Este repositório contém exemplos de código C/C++ para fins educacionais, abrangendo desde conceitos básicos até estruturas de dados e validações. O objetivo é documentar o processo de aprendizado, não fornecer um produto executável ou biblioteca pronta para uso.

## Estrutura do repositório

Os exercícios estão organizados em diretórios temáticos:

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

- **tests/** - Testes automatizados (privacidade das fixtures e regressão C++)

## Como explorar os exercícios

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

## Testes automatizados

Os testes Python sob `tests/` cobrem a privacidade das fixtures, uma regressão C++ e o validador de CPF em C99. Execute a suíte completa com:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

- **Privacidade das fixtures** (`tests/test_client_fixtures_privacy.py`): verifica se as fixtures em `toUNASP/GHS/Gravar/arquivos/Clientes/` contêm apenas dados sintéticos (ausência de e-mails reais, CPFs não sintéticos, marcadores esperados).
- **Regressão C++** (`tests/test_ordenar_valor.py`): compila `toUNASP/funcoes/ordenarValor.cpp` com g++ em um diretório temporário e cobre os cenários de busca (palavra encontrada e não encontrada) e entrada vazia/EOF. Os testes C++ pulam somente se g++ não estiver disponível; falhas de compilação são tratadas como erro, não como pulo.
- **Validador de CPF** (`tests/test_validar_cpf.py`): compila `toUNASP/ValidarCPF/CPF.c` em C99 com `gcc -Wall -Wextra -Werror` e testa entrada sintética válida, checksum inválido, sequência repetida, comprimentos incorretos, caracteres não numéricos, buffer truncado e EOF. O teste pula somente se gcc não estiver disponível; falha de compilação é erro.

**Escopo limitado**: esses testes validam os padrões das fixtures e o comportamento dos binários compilados de `ordenarValor.cpp` e `ValidarCPF/CPF.c`. Eles não testam a funcionalidade dos demais programas C/C++ do repositório.

## Limitações conhecidas

- **Estágios diferentes**: Os exercícios foram criados em momentos distintos e podem ter níveis de qualidade ou completude variados
- **Dependências de plataforma**: Código com chamadas específicas de Windows/DOS pode falhar em outros sistemas operacionais
- **Erros conhecidos**: Alguns exemplos podem conter problemas de sintaxe, boas práticas ou lógica que não foram corrigidos intencionalmente para preservar o contexto didático
- **Sem build global**: Não há um alvo único de compilação; cada exercício deve ser tratado individualmente
- **Artefatos binários**: Arquivos `.exe` e `.o` presentes no repositório podem ter sido gerados em outro ambiente e não devem ser tratados como código-fonte canônico

## Privacidade e fixtures

As fixtures atuais em `toUNASP/GHS/Gravar/arquivos/Clientes/` são sintéticas e foram verificadas pelo teste de privacidade. No entanto:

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

O workflow foi adicionado localmente ao repositório, mas ainda não há resultado de execução remota confirmado. Não se deve alegar que os gates passaram no CI sem evidência de uma execução real.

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
