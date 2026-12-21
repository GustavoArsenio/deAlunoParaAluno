#include <stdio.h>
#include <stdbool.h>

struct dicionario {
    char palavra[20];
    char definicao[50];
};

bool compararStrings(const char palavra1[], const char palavra2[]) {
    int i = 0;
    while (palavra1[i] == palavra2[i] &&
           palavra1[i] != '\0' &&
           palavra2[i] != '\0') {
        i++;
    }
    if (palavra1[i] == '\0' && palavra2[i] == '\0') {
        return true;
    } else {
        return false;
    }
}

int procurarString(const struct dicionario lingua[], const char procurar[], const int numDePalavras) {
    int i = 0;
    while (i < numDePalavras) {
        if (compararStrings(procurar, lingua[i].palavra)) {
            return i;
        }
        i++;
    }
    return -1;
}

int main(void) {
    char palavra2[20] = {'\0'};
    int resultadoPesquisa;

    const struct dicionario portugues[] = {
        {"oi", "Cumprimento"},
        {"tchau", "Despedida"}
    };
    const int NUMERODEDEFINICOES = sizeof(portugues) / sizeof(portugues[0]);

    printf("Digite a palavra: ");
    if (scanf("%19s", palavra2) != 1) {
        printf("\n");
        return 0;
    }

    resultadoPesquisa = procurarString(portugues, palavra2, NUMERODEDEFINICOES);

    if (resultadoPesquisa != -1) {
        printf("%s\n", portugues[resultadoPesquisa].definicao);
    } else {
        printf("Palavra nao encontrada\n");
    }

    return 0;
}
