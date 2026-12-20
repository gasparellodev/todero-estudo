#!/usr/bin/env python3
"""Regra de preço de 20/12 (Vinícius: "pode subir o preço e colocar nossa margem").

P1 = max(oferta do concorrente, custo do pack + 89.333), arredondado para cima em ...900.
  (89.333 = (meta de margem conservadora 20.000 + 1,4 × frete 24.000) / 0,6)
Escada:
  2 packs: custo 2C, frete 1F, margem conservadora >= 30.000 e preço por unidade menor que P1
           P2 = max(2C + 106.000, 1,5 × P1), arredondado em ...900
  3 packs (onde faz sentido): P3 = max(3C + 106.000, 2 × P1), arredondado em ...900
Margens (fórmula do BRIEF, frete 24.000):
  otimista     = 0,75 × (P − C) − F        (75% entregues, recusa = 1 frete)
  conservadora = 0,6 × (P − C) − 1,4 × F   (60% entregues, recusa = 2 fretes)

Uso: importado pelo montador (mescla_drop.py) e pelo build para as Notas.
"""
import math

FRETE = 24000
META = 20000
SOMA_P1 = math.ceil((META + 1.4 * FRETE) / 0.6)  # 89.334 → usamos 89.333 arredondado acima
MIN_KIT = 30000


def r900(x):
    """Arredonda para cima até o próximo valor terminado em 900 (…900)."""
    return int(math.ceil((x - 900) / 1000) * 1000 + 900)


def margens(preco, custo, frete=FRETE):
    otim = 0.75 * (preco - custo) - frete
    cons = 0.6 * (preco - custo) - 1.4 * frete
    return round(otim), round(cons)


def escada(custo_pack, ref_concorrente, com_tres):
    p1 = r900(max(ref_concorrente or 0, custo_pack + 89333))
    p2 = r900(max(2 * custo_pack + (MIN_KIT + 1.4 * FRETE) / 0.6, 1.5 * p1))
    out = [(1, p1), (2, p2)]
    if com_tres:
        p3 = r900(max(3 * custo_pack + (MIN_KIT + 1.4 * FRETE) / 0.6, 2 * p1))
        if p3 / 3 < p2 / 2:
            out.append((3, p3))
    for k, p in out:
        assert p / k <= p1, (k, p, p1)
        _, cons = margens(p, k * custo_pack)
        assert cons >= (META if k == 1 else MIN_KIT) - 1, (k, p, cons)
    return out
