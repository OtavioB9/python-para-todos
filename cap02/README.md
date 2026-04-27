# Python para Todos — Exercícios Resolvidos

Repositório com os exercícios resolvidos do livro **Python para Todos** de Charles Severance (Dr. Chuck).

Fiz esse repositório pra registrar minha evolução estudando Python do zero pelo livro. Cada capítulo tem os exercícios resolvidos e comentados.

---

## Capítulo 2 — Variáveis, Expressões e Declarações

### O que aprendi nesse capítulo

- Como usar o `input()` e converter a entrada do usuário para `int` ou `float`
- Diferença entre os operadores `/`, `//` e `%`
- Como a precedência de operadores funciona na prática
- Caracteres de escape como `\n` para quebra de linha
- Boas práticas de estilo com PEP 8

### Exercícios

| Exercício | Descrição |
|---|---|
| Ex. 2 | Solicita o nome do usuário e exibe uma saudação |
| Ex. 3 | Calcula o valor a pagar com base em horas trabalhadas e taxa por hora |
| Ex. 4 | Avalia expressões aritméticas e identifica o tipo de cada resultado |
| Ex. 5 | Converte temperatura de Celsius para Fahrenheit |

### Pontos importantes

- `input()` sempre retorna `str`, então a conversão precisa envolver o retorno: `int(input(...))`
- `//` retorna o quociente inteiro, mas se um dos operandos for `float` o resultado também vira `float`
- `%` retorna o resto da divisão
- `/` sempre retorna `float` em Python 3, mesmo dividindo dois inteiros
- Sem espaço entre nome de função e parêntese: `print(x)` certo, `print (x)` errado (PEP 8)
