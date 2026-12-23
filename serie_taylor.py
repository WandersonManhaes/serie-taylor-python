"""Polinômio de Taylor de uma função qualquer digitada pelo usuário.

P(x) = soma, de k = 0 até n, de f⁽ᵏ⁾(a) / k! · (x - a)ᵏ
"""
from tokenize import TokenError

import sympy as sp
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication,
    parse_expr,
    standard_transformations,
)

x = sp.Symbol("x", real=True)

# Nomes aceitos na digitação, incluindo os usados em português.
NOMES = {
    "x": x,
    "e": sp.E,
    "sen": sp.sin,
    "tg": sp.tan,
    "ln": sp.log,
    "raiz": sp.sqrt,
}
REGRAS = standard_transformations + (convert_xor, implicit_multiplication)


def ler_expressao(texto):
    """Converte o texto digitado em uma expressão do SymPy."""
    return parse_expr(texto, local_dict=NOMES, transformations=REGRAS)


def polinomio_taylor(f, a, n):
    """Devolve o polinômio de Taylor de f, de grau até n, em torno de a."""
    polinomio = sp.Integer(0)
    derivada = f

    for k in range(n + 1):
        coeficiente = derivada.subs(x, a)
        # sign(0) aparece em pontos angulosos, como o de |x| em x = 0.
        anguloso = any(s.args[0].subs(x, a) == 0 for s in derivada.atoms(sp.sign))
        if anguloso or not coeficiente.is_finite or not coeficiente.is_real:
            raise ValueError(
                f"não foi possível obter a derivada de ordem {k} em x = {a}."
            )
        polinomio += coeficiente / sp.factorial(k) * (x - a) ** k
        derivada = sp.diff(derivada, x)

    return polinomio


if __name__ == "__main__":
    print("Exemplos de função: sen(x)   e^x   ln(1 + x)   x^2 * cos(x)")
    try:
        f = ler_expressao(input("f(x) = "))
        a = ler_expressao(input("Centro a = "))
        grau = input("Grau n = ").strip()
        if f.free_symbols - {x}:
            raise ValueError("use apenas a variável x na função.")
        if a.free_symbols:
            raise ValueError("o centro deve ser um número.")
        if not grau.isdecimal():
            raise ValueError("o grau deve ser um número inteiro, 0 ou maior.")
        n = int(grau)

        p = polinomio_taylor(f, a, n)
        print("\nPolinômio de Taylor:")
        print("P(x) =", p)

        ponto = ler_expressao(input("\nComparar f e P em x = "))
        valor_f = sp.N(f.subs(x, ponto))
        valor_p = sp.N(p.subs(x, ponto))
        print("f(x) =", valor_f)
        print("P(x) =", valor_p)
        print("Erro =", sp.N(abs(valor_f - valor_p), 3))
    except (SyntaxError, TokenError, TypeError, AttributeError):
        print("Expressão inválida. Confira os parênteses e os operadores.")
    except ValueError as erro:
        print("Erro:", erro)
