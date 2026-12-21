# AGENTS.md

## Propósito

Este repositório é voltado a estudos em C/C++, com exemplos didáticos, utilitários e fixtures de teste. O arquivo `readme.txt` o descreve como um repositório para primeiros contatos com código.

## Estrutura observada

- Fontes C/C++ distribuídos por pastas temáticas, incluindo `ListaConcaternada/`, `PercorrerMatriz/`, `toUNASP/funcoes/`, `toUNASP/login/`, `toUNASP/GHS/Gravar/` e `toUNASP/ValidarCPF/`.
- Arquivos de teste Python sob `tests/`: `tests/test_client_fixtures_privacy.py` (gate de privacidade das fixtures) e `tests/test_ordenar_valor.py` (teste de regressão C++ que compila `toUNASP/funcoes/ordenarValor.cpp` com g++ em diretório temporário).
- Fixtures sintéticas em `toUNASP/GHS/Gravar/arquivos/Clientes/`. Não abrir nem reproduzir seu conteúdo durante contribuições comuns.
- Artefatos binários ou intermediários podem existir, como `toUNASP/test.exe` e `toUNASP/test.o`.

## Privacidade e fixtures

- Fixtures devem permanecer sintéticas. Nomes, CPFs, RGs, e-mails e demais dados de clientes não devem ser reais nem copiados para o repositório.
- Não imprimir, citar em mensagens, colar em issues ou inserir em documentação valores pessoais presentes em fixtures.
- Antes de publicar qualquer alteração que toque dados de teste, revisar se nomes, documentos, contatos, endereços ou identificadores são sintéticos e genéricos.
- O histórico do Git pode conter versões anteriores de dados. Não assumir que apagar um valor no estado atual remove dados de revisões antigas; revisão de privacidade deve considerar o conteúdo versionado antes de publicação.
- Não sugerir ignorar dados em massa como forma de resolver privacidade ou organização.

## Comandos de validação

### Testes automatizados (unittest)

Os testes sob `tests/` usam `unittest` e podem ser executados com:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.test_client_fixtures_privacy tests.test_ordenar_valor -v
```

- O teste de privacidade (`tests/test_client_fixtures_privacy.py`) verifica padrões sintéticos em arquivos `.txt` sob o diretório de fixtures, incluindo ausência de e-mails, CPFs não sintéticos e presença de marcadores esperados.
- O teste de regressão C++ (`tests/test_ordenar_valor.py`) compila `toUNASP/funcoes/ordenarValor.cpp` com g++ em um diretório temporário e cobre os cenários de busca (palavra encontrada e não encontrada) e entrada vazia/EOF. Ele pula somente se g++ não estiver disponível; falha de compilação é erro, não pulo.

Para executar apenas o teste de regressão C++:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.test_ordenar_valor -v
```

### Compilação C/C++

O ambiente inspecionado possui `gcc`, `g++`, `make` e `cmake` disponíveis no PATH. Não há um alvo de compilação único comprovado para todo o repositório: a compilação geral dos demais exemplos continua fora do escopo dos testes automatizados acima, que cobrem apenas `ordenarValor.cpp`. Exemplos individuais podem exigir incluir cabeçalhos locais, bibliotecas específicas ou ajustes de plataforma antes de compilar.

Não afirmar que a compilação ou os testes passam sem executar esses comandos no ambiente relevante.

### Workflow mínimo de CI

O arquivo `.github/workflows/tests.yml` configura um workflow mínimo de GitHub Actions que roda nos eventos `push` e `pull_request`. Ele usa Python 3.10, exige a presença do `g++` (falha imediatamente se indisponível) e executa somente os dois gates documentados: o teste de privacidade das fixtures (`tests.test_client_fixtures_privacy`) e o teste de regressão C++ (`tests.test_ordenar_valor`).

O workflow foi adicionado localmente ao repositório, mas ainda não há resultado de execução remota confirmado. Não se deve alegar que os gates passaram no CI sem evidência de uma execução real.

## Limitações e cuidados por plataforma

- Há código com dependências típicas de ambientes Windows/DOS, como chamadas a `system("pause")` e cabeçalhos como `conio.h`. Esses trechos podem não funcionar em Linux/macOS ou exigem adaptação.
- Arquivos `.exe` e `.o` indicam artefatos possivelmente gerados em outro ambiente; não tratá-los como fonte canônica nem executá-los sem necessidade.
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
