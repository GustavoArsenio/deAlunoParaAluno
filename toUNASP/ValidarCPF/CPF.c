#include <stdio.h>
#include <string.h>

/*
 * validaCPF - Verifica se uma string de 11 dígitos representa um CPF válido.
 *
 * Algoritmo:
 *   1. Rejeita nulo, comprimento != 11, não-dígitos e sequências repetidas.
 *   2. Calcula o primeiro dígito verificador (pesos 10..2 sobre os 9 primeiros).
 *   3. Calcula o segundo dígito verificador (pesos 11..2 sobre os 10 primeiros).
 *   4. Compara os dígitos calculados com os dois últimos da string.
 *
 * Retorna 1 se válido, 0 se inválido.
 *
 * ATENÇÃO: este algoritmo verifica apenas formato e checksum; não confirma
 * existência real nem titularidade do CPF.
 */
int validaCPF(const char *cpf)
{
    int i, sum, rest, digit;

    /* Rejeitar ponteiro nulo ou comprimento errado. */
    if (cpf == NULL || strlen(cpf) != 11) {
        return 0;
    }

    /* Verificar se todos os caracteres são dígitos ASCII. */
    for (i = 0; i < 11; i++) {
        if (cpf[i] < '0' || cpf[i] > '9') {
            return 0;
        }
    }

    /* Rejeitar sequências de 11 dígitos iguais (ex.: 000...0, 111...1). */
    {
        int all_same = 1;
        for (i = 1; i < 11; i++) {
            if (cpf[i] != cpf[0]) {
                all_same = 0;
                break;
            }
        }
        if (all_same) {
            return 0;
        }
    }

    /* Primeiro dígito verificador: pesos 10, 9, ..., 2 sobre cpf[0..8]. */
    sum = 0;
    for (i = 0; i < 9; i++) {
        sum += (cpf[i] - '0') * (10 - i);
    }
    rest = sum % 11;
    digit = (rest < 2) ? 0 : 11 - rest;
    if (digit != (cpf[9] - '0')) {
        return 0;
    }

    /* Segundo dígito verificador: pesos 11, 10, ..., 2 sobre cpf[0..9]. */
    sum = 0;
    for (i = 0; i < 10; i++) {
        sum += (cpf[i] - '0') * (11 - i);
    }
    rest = sum % 11;
    digit = (rest < 2) ? 0 : 11 - rest;
    if (digit != (cpf[10] - '0')) {
        return 0;
    }

    return 1;
}

int main(void)
{
    char input[64];
    int ch;
    size_t byte_count = 0;

    printf("Digite o CPF (11 digitos, sem pontos ou tracos): ");

    /* Read bytes one at a time to count actual input length including
       embedded NULs.  fgets + strlen cannot distinguish a C-inserted NUL
       terminator from a NUL byte that came from the user's input. */
    for (;;) {
        ch = getchar();
        if (ch == EOF) {
            /* If nothing was read at all, treat as read error / empty. */
            if (byte_count == 0) {
                printf("Erro na leitura da entrada.\n");
                return 1;
            }
            break;
        }
        if (ch == '\n') {
            /* End of line — stop reading this record. */
            break;
        }
        if (ch == '\0') {
            printf("CPF invalido.\n");
            return 1;
        }
        if (byte_count >= sizeof(input) - 1) {
            printf("Entrada muito longa.\n");
            return 1;
        }
        input[byte_count++] = (char)ch;
    }

    /* Reject a line that filled the buffer's data capacity. */
    if (byte_count >= sizeof(input) - 1) {
        printf("Entrada muito longa.\n");
        return 1;
    }

    /* NUL-terminate for validaCPF. */
    input[byte_count] = '\0';

    if (!validaCPF(input)) {
        printf("CPF invalido.\n");
        return 1;
    }

    printf("Formato e checksum validos.\n");
    return 0;
}
