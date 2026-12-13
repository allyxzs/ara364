#!/usr/bin/env python3
"""Gera assets/demo.gif e assets/print.png do ARA 364.

O texto exibido é a saída REAL de `./bin/ara364 demo`, capturada na hora;
a ficha de inventário é simulada com PIL (padrão da família ARA: 820px).
Requer maxima via $MAXIMA, ~/maxima-ara364 ou PATH.
"""

import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LARGURA, ALTURA = 820, 460
CABECALHO = 38
MARGEM = 20
FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONTE_NEGRITO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

FUNDO = (232, 211, 172)
FUNDO_CABECALHO = (201, 161, 101)
TEXTO = (61, 47, 26)
VERDE = (30, 77, 59)
AZUL = (30, 77, 59)
CINZA = (61, 47, 26)


def capturar_demo():
    resultado = subprocess.run(
        [os.path.join(RAIZ, "bin", "ara364"), "demo"],
        cwd=RAIZ,
        env=os.environ.copy(),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if resultado.returncode != 0:
        sys.stderr.write(resultado.stderr)
        raise SystemExit("Erro ao executar ./bin/ara364 demo")
    return resultado.stdout.rstrip("\n").split("\n")


def desenhar(linhas, fonte, fonte_negrito, altura_linha, visiveis):
    imagem = Image.new("RGB", (LARGURA, ALTURA), FUNDO)
    desenho = ImageDraw.Draw(imagem)
    desenho.rectangle([0, 0, LARGURA, CABECALHO], fill=FUNDO_CABECALHO)
    for i, cor in enumerate([(248, 81, 73), (210, 153, 34), (63, 185, 80)]):
        x = MARGEM + i * 24
        desenho.ellipse([x, 13, x + 12, 25], fill=cor)
    desenho.text(
        (LARGURA // 2, CABECALHO // 2),
        "ara364 — álgebra comutativa (ficha de inventário)",
        font=fonte,
        fill=CINZA,
        anchor="mm",
    )
    y = CABECALHO + 14
    for linha in linhas[:visiveis]:
        if linha.startswith("$"):
            cor, usada = VERDE, fonte_negrito
        elif linha.startswith("=="):
            cor, usada = AZUL, fonte_negrito
        elif linha.startswith("ARA 364"):
            cor, usada = VERDE, fonte_negrito
        else:
            cor, usada = TEXTO, fonte
        desenho.text((MARGEM, y), linha, font=usada, fill=cor)
        y += altura_linha
    return imagem


def main():
    linhas_demo = capturar_demo()
    todas = ["$ ./bin/ara364 demo"] + linhas_demo

    tamanho = 14
    fonte = ImageFont.truetype(FONTE, tamanho)
    while tamanho > 10 and max(
        fonte.getlength(linha) for linha in todas
    ) > LARGURA - 2 * MARGEM:
        tamanho -= 1
        fonte = ImageFont.truetype(FONTE, tamanho)
    fonte_negrito = ImageFont.truetype(FONTE_NEGRITO, tamanho)
    altura_linha = tamanho + 5
    visiveis = (ALTURA - CABECALHO - 20) // altura_linha

    print_png = desenhar(todas, fonte, fonte_negrito, altura_linha, visiveis)
    caminho_print = os.path.join(RAIZ, "assets", "print.png")
    print_png.save(caminho_print)

    quadros = []
    total = len(todas)
    passo = 1
    for fim in range(min(visiveis, 10), total + passo, passo):
        fim = min(fim, total)
        inicio = max(0, fim - visiveis)
        quadros.append(
            desenhar(
                todas[inicio:fim], fonte, fonte_negrito, altura_linha, visiveis
            )
        )
        if fim == total:
            break
    caminho_gif = os.path.join(RAIZ, "assets", "demo.gif")
    duracoes = [550] * len(quadros)
    duracoes[-1] = 3000
    quadros = [
        quadro.quantize(colors=8, method=Image.MEDIANCUT, dither=Image.NONE)
        for quadro in quadros
    ]
    quadros[0].save(
        caminho_gif,
        save_all=True,
        append_images=quadros[1:],
        duration=duracoes,
        loop=0,
        optimize=True,
    )
    print(f"assets/print.png e assets/demo.gif gerados ({len(quadros)} quadros).")


if __name__ == "__main__":
    main()
