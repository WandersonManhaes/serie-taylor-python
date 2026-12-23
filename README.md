# Série de Taylor em Python

Calcula o polinômio de Taylor de uma função digitada pelo usuário, em torno de um ponto `a` e até o grau `n`, e compara o resultado com a função original.

$$P(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}\,(x-a)^k$$

## Como executar

```
pip install -r requirements.txt
python serie_taylor.py
```

## Exemplo

```
f(x) = sen(x)
Centro a = 0
Grau n = 5

Polinômio de Taylor:
P(x) = x**5/120 - x**3/6 + x
```

Na saída, `**` indica potência. Na entrada, `x^2` e `x**2` são aceitos.

## O que se pode digitar

- Funções: `sen` ou `sin`, `cos`, `tg` ou `tan`, `ln` ou `log` (base e), `exp`, `raiz` ou `sqrt`
- Constantes: `e` e `pi`

A função precisa ter derivadas no centro escolhido. Por exemplo, `ln(x)` não pode ser desenvolvida em `a = 0`.
