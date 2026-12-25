# AGENTS.md

## Propósito

Este repositório é voltado a estudos em C/C++, com exemplos didáticos, utilitários e fixtures de teste. O arquivo `readme.txt` o descreve como um repositório para primeiros contatos com código.

## Estrutura observada

- Fontes C/C++ distribuídos por pastas temáticas, incluindo `ListaConcaternada/`, `PercorrerMatriz/`, `toUNASP/funcoes/`, `toUNASP/login/`, `toUNASP/GHS/Gravar/` e `toUNASP/ValidarCPF/`.
- Arquivos de teste Python sob `tests/`: `tests/test_client_fixtures_privacy.py` (privacidade das fixtures), `tests/test_ordenar_valor.py` (regressão C++ compilada com g++ em diretório temporário) e `tests/test_validar_cpf.py` (compilação C99 e testes de CLI do validador de CPF).
- Fixtures sintéticas. Não abrir nem reproduzir seu conteúdo durante contribuições comuns.

## Artefatos gerados

Os artefatos de build (`.exe`, `.o`, `.gch` e `gmon.out`) não são rastreados no estado atual deste branch e estão cobertos pelo `.gitignore` na raiz do repositório. Isso não implica que o histórico seja limpo; revisões anteriores podem conter esses arquivos. Arquivos binários presentes no disco local podem ter sido gerados em outro ambiente e não devem ser tratados como código-fonte canônico nem executados sem necessidade.

## Arquivo RAR preservado

O repositório contém um arquivo RAR que foi preservado sem inspeção do seu conteúdo. Não se afirma que ele contém código-fonte nem que é seguro para execução ou extração.

## Privacidade e fixtures

- Fixtures devem permanecer sintéticas. Nomes, CPFs, RGs, e-mails e demais dados de clientes não devem ser reais nem copiados para o repositório.
- Não imprimir, citar em mensagens, colar em issues ou inserir em documentação valores pessoais presentes em fixtures.
- Antes de publicar qualquer alteração que toque dados de teste, revisar se nomes, documentos, contatos, endereços ou identificadores são sintéticos e genéricos.
- O histórico do Git pode conter versões anteriores de dados. Não assumir que apagar um valor no estado atual remove dados de revisões antigas; revisão de privacidade deve considerar o conteúdo versionado antes de publicação. A limpeza no branch atual não resolve dados presentes em revisões anteriores do histórico.
- Não sugerir ignorar dados em massa como forma de resolver privacidade ou organização.

## Comandos de validação

### Testes automatizados (unittest)

Os testes sob `tests/` usam `unittest` e podem ser executados com:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

- O teste de privacidade (`tests/test_client_fixtures_privacy.py`) verifica padrões e marcadores definidos em arquivos `.txt` sob o diretório de fixtures (ausência de e-mails, CPFs não sintéticos, presença de marcadores esperados). O teste valida os padrões especificados; ele não prova a ausência geral de todos os dados pessoais possíveis.
- O teste de regressão C++ (`tests/test_ordenar_valor.py`) compila `toUNASP/funcoes/ordenarValor.cpp` com g++ em um diretório temporário e cobre os cenários de busca (palavra encontrada e não encontrada) e entrada vazia/EOF. Ele pula somente se g++ não estiver disponível; falha de compilação é erro, não pulo.
- O teste do CPF (`tests/test_validar_cpf.py`) compila `toUNASP/ValidarCPF/CPF.c` como C99 com `gcc -Wall -Wextra -Werror` em diretório temporário e cobre entrada sintética válida, vetor independente de checksum, checksum inválido, sequência repetida, comprimentos inválidos, caracteres não numéricos, NUL embutido, truncamento de entrada longa e EOF. Ele pula somente se gcc não estiver disponível; falha de compilação é erro, não pulo.

Para executar apenas o teste de regressão C++:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.test_ordenar_valor -v
```

### Compilação C/C++

O ambiente inspecionado possui `gcc`, `g++`, `make` e `cmake` disponíveis no PATH. Não há um alvo de compilação único comprovado para todo o repositório: os testes automatizados cobrem `ordenarValor.cpp` e `toUNASP/ValidarCPF/CPF.c`, não os demais exemplos. Os testes compilam esses dois fontes em diretórios temporários; isso não estabelece que todos os exemplos didáticos do repositório compilam ou funcionam corretamente. Exemplos individuais podem exigir incluir cabeçalhos locais, bibliotecas específicas ou ajustes de plataforma antes de compilar.

Não afirmar que a compilação ou os testes passam sem executar esses comandos no ambiente relevante.

### Workflow mínimo de CI

O arquivo `.github/workflows/tests.yml` configura um workflow mínimo de GitHub Actions que roda nos eventos `push` e `pull_request`. Ele usa Python 3.10, exige a presença do `g++` e executa toda a suíte `unittest`, incluindo privacidade das fixtures, regressão C++ e validador de CPF. O runner Ubuntu fornece `gcc`, que é exigido pelo teste de CPF; ausência de qualquer compilador gera falha, não skip.

O run 51623219094 do workflow concluiu com sucesso no HEAD `17fba5c9750a99c12f99faf544261077e3d5b5ce`, incluindo o job `unittest` com Python 3.10, verificação de `g++`/`gcc` e execução da suíte descrita acima. Essa evidência se limita ao workflow e aos arquivos cobertos por ele; não comprova compilação dos demais exemplos nem saneamento do histórico.

## Limitações e cuidados por plataforma

- Há código com dependências típicas de ambientes Windows/DOS, como chamadas a `system("pause")` e cabeçalhos como `conio.h`. Esses trechos podem não funcionar em Linux/macOS ou exigem adaptação.
- Alguns exemplos usam entradas/saídas interativas, arquivos de texto ou caminhos relativos. O comportamento pode variar conforme o sistema de arquivos, o terminal e o compilador.
- Erros evidentes de sintaxe ou boas práticas podem existir em fontes didáticos, como chamadas incompletas, protótipos locais desnecessários, funções sem retorno adequado ou uso de APIs específicas de plataforma. Corrigir apenas quando a tarefa pedir e preservar o objetivo didático do exemplo.

## Regras para contribuições

- Fazer alterações pequenas, verificáveis e alinhadas ao propósito didático do repositório.
- Preservar alterações existentes não relacionadas à tarefa.
- Não ler ou copiar conteúdo de fixtures reais/clientes sem necessidade explícita e segura.
- Ao modificar código com dados de entrada, usar valores claramente sintéticos.
- Ao criar testes, evitar depender de rede, instalação de dependências ou execução de binários desconhecidos.
- Ao alterar `toUNASP/funcoes/ordenarValor.cpp`, executar o teste de regressão com `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.test_ordenar_valor -v` antes de contribuir.
- Documentar apenas comandos comprovados pelo estado do repositório ou executados no ambiente de contribuição.
- Não alegar que testes, compilações ou validações passaram sem evidência de execução.
