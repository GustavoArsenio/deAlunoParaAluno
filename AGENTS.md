# AGENTS.md

## Propósito

Este repositório é voltado a estudos em C/C++, com exemplos didáticos, utilitários e fixtures de teste. O arquivo `readme.txt` o descreve como um repositório para primeiros contatos com código.

## Estrutura observada

- Fontes C/C++ distribuídos por pastas temáticas, incluindo `ListaConcaternada/`, `PercorrerMatriz/`, `toUNASP/funcoes/`, `toUNASP/login/`, `toUNASP/GHS/Gravar/` e `toUNASP/ValidarCPF/`.
- Arquivos de teste Python sob `tests/`; o arquivo existente é `tests/test_client_fixtures_privacy.py`.
- Fixtures sintéticas em `toUNASP/GHS/Gravar/arquivos/Clientes/`. Não abrir nem reproduzir seu conteúdo durante contribuições comuns.
- Artefatos binários ou intermediários podem existir, como `toUNASP/test.exe` e `toUNASP/test.o`.

## Privacidade e fixtures

- Fixtures devem permanecer sintéticas. Nomes, CPFs, RGs, e-mails e demais dados de clientes não devem ser reais nem copiados para o repositório.
- Não imprimir, citar em mensagens, colar em issues ou inserir em documentação valores pessoais presentes em fixtures.
- Antes de publicar qualquer alteração que toque dados de teste, revisar se nomes, documentos, contatos, endereços ou identificadores são sintéticos e genéricos.
- O histórico do Git pode conter versões anteriores de dados. Não assumir que apagar um valor no estado atual remove dados de revisões antigas; revisão de privacidade deve considerar o conteúdo versionado antes de publicação.
- Não sugerir ignorar dados em massa como forma de resolver privacidade ou organização.

## Comandos comprovados pela inspeção

### Teste de privacidade das fixtures

O teste Python existente usa `unittest` e pode ser executado com:

```bash
python3 -m unittest tests.test_client_fixtures_privacy
```

Esse teste verifica padrões sintéticos em arquivos `.txt` sob o diretório de fixtures, incluindo ausência de e-mails, CPFs não sintéticos e presença de marcadores esperados. Ele foi encontrado no repositório, mas não foi executado durante a criação deste `AGENTS.md`.

### Compilação C/C++

O ambiente inspecionado possui `gcc`, `g++`, `make` e `cmake` disponíveis no PATH. Não há um alvo de compilação único comprovado para todo o repositório. Exemplos individuais podem exigir incluir cabeçalhos locais, bibliotecas específicas ou ajustes de plataforma antes de compilar.

Não afirmar que a compilação ou os testes passam sem executar esses comandos no ambiente relevante.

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
- Documentar apenas comandos comprovados pelo estado do repositório ou executados no ambiente de contribuição.
- Não alegar que testes, compilações ou validações passaram sem evidência de execução.
