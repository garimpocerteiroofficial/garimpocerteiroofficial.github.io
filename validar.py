#!/usr/bin/env python3
"""Valida achadinhos/produtos.json antes de publicar. Uso: python3 validar.py [arquivo]"""
import json
import sys
from pathlib import Path

LOJAS = {"mercadolivre", "shopee"}
OBRIGATORIOS = ("id", "loja", "categoria", "titulo", "preco", "link")


def main():
    arq = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("produtos.json")
    try:
        dados = json.loads(arq.read_text(encoding="utf-8"))
    except Exception as e:  # JSON quebrado derruba a página inteira
        print(f"ERRO: JSON inválido: {e}")
        return 1
    erros, ids = [], set()
    for i, p in enumerate(dados.get("produtos", []), 1):
        tag = f"item {i} ({p.get('id', '?')})"
        for campo in OBRIGATORIOS:
            if p.get(campo) in (None, ""):
                erros.append(f"{tag}: falta '{campo}'")
        if p.get("loja") not in LOJAS:
            erros.append(f"{tag}: loja deve ser mercadolivre ou shopee")
        if not isinstance(p.get("preco"), (int, float)) or p.get("preco", 0) <= 0:
            erros.append(f"{tag}: preco deve ser número maior que 0")
        if p.get("preco_antes") is not None and p["preco_antes"] <= p.get("preco", 0):
            erros.append(f"{tag}: preco_antes deve ser maior que preco (ou remova)")
        if not str(p.get("link", "")).startswith("https://"):
            erros.append(f"{tag}: link deve começar com https://")
        if p.get("id") in ids:
            erros.append(f"{tag}: id repetido")
        ids.add(p.get("id"))
    if erros:
        print("\n".join(erros))
        return 1
    print(f"OK: {len(ids)} produto(s) válido(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
