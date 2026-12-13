# ARA 364 — Álgebra comutativa em Maxima

![demo do ARA 364](assets/demo.gif)

![logo do ARA 364](assets/logo.svg)

> **Ideais, sem resto**

Agente de álgebra comutativa da família ARA, de **allyxzs**, escrito em
**Maxima**. O núcleo implementa por conta própria a aritmética de
polinômios em duas variáveis sobre ℚ — soma, produto, divisão
multivariada com resto, S-polinômios e o algoritmo de Buchberger até a
base de Gröbner reduzida — sem delegar a conta ao pacote `grobner` do
Maxima (ele só aparece nos testes, como conferência cruzada). A
interface é uma **ficha de inventário de armazém em papel kraft**, com
etiquetas, linhas pautadas, verde-garrafa e o carimbo **RESTO ZERO**.

![print da demo](assets/print.png)

![gráfico da ficha de inventário](assets/grafico.svg)

## Resultados reais

| Item | Resultado |
| --- | --- |
| GB lex de ⟨x²−y, xy−1⟩ | {x − y², y³ − 1}, colength 3, monômios padrão 1, y, y² |
| GB lex de ⟨x²+y²−1, xy−1/4⟩ | {x + 4y³ − 4y, y⁴ − y² + 1/16}, colength 4 (4 pontos) |
| Divisão de x²y+x+1 por (x²−y, xy−1) | quocientes y, 0; resto x + y² + 1 |
| S(x²−y, xy−1) | x − y² |
| Hilbert de k[x,y]/⟨x², xy⟩ | H = 1, 2, 1, 1, 1, …; série 1 + 2t + t²/(1−t) |
| Dimensão de Krull | k[x,y]: 2; /⟨x²,xy⟩: 1; /I₁: 0; /⟨1⟩: −1 |
| Radical | x ∉ ⟨x²,xy⟩, x² ∈ ⟨x²,xy⟩ ⇒ x ∈ radical = ⟨x⟩ |
| Localização | (1+x)(1−x+x²−x³) = 1−x⁴: 1+x é unidade em (x,y) |
| Nakayama | R=k[x,y]/⟨x²,y⟩: dim M=2, dim mM=1, 1 gerador mínimo |

## Como rodar

Requer Maxima (no Ubuntu: `sudo apt-get install -y maxima`). O lançador
procura o binário em `$MAXIMA`, em `~/maxima-ara364/root/usr/bin/maxima`
(extração local de `.deb`s) ou no `PATH`.

```sh
chmod +x bin/ara364
./bin/ara364 --version   # ARA 364 1.0.0
./bin/ara364 demo
make test                # 65 testes do núcleo + 10 de integração
make serve               # http://127.0.0.1:3640/
```

Saída real de `./bin/ara364 demo`:

```text
ARA 364 - Álgebra comutativa em Maxima
Ideais, sem resto

== Base de Gröbner (lex, x > y), Buchberger próprio ==
I1 = <x^2 - y, x*y - 1>  ->  {x - y^2, y^3 - 1}
   colength = 3, dimensão de Krull = 0, monômios padrão: 1, y, y^2
I2 = <x^2 + y^2 - 1, x*y - 1/4>  ->  {x + 4*y^3 - 4*y, y^4 - y^2 + 1/16}
   colength = 4 (4 pontos em C^2), dimensão = 0

== Divisão multivariada ==
f = x^2*y + x + 1 dividido por (x^2 - y, x*y - 1):
   quocientes: y, 0   resto: x + y^2 + 1
x^3 - 1 pertence a I1? sim (resto zero)
S(x^2 - y, x*y - 1) = x - y^2
```

## Comandos

```text
./bin/ara364 demo       demonstração determinística
./bin/ara364 grobner    bases de Gröbner lex (Buchberger próprio)
./bin/ara364 divisao    divisão multivariada com resto
./bin/ara364 hilbert    função e série de Hilbert
./bin/ara364 dimensao   dimensão de Krull
./bin/ara364 radical    radical e Nullstellensatz
./bin/ara364 local      localização no ideal maximal
./bin/ara364 nakayama   lema de Nakayama em exemplo
./bin/ara364 test       testes do núcleo
./bin/ara364 grafico    SVG da ficha de inventário
./bin/ara364 pagina     HTML da ficha (usado pela web)
./bin/ara364 serve      web em http://127.0.0.1:3640/
./bin/ara364 --version  versão
```

Exemplo real, `./bin/ara364 grobner`:

```text
I1 = <x^2 - y, x*y - 1>
GB lex reduzida: {x - y^2, y^3 - 1}
critério de Buchberger: ok
I2 = <x^2 + y^2 - 1, x*y - 1/4>
GB lex reduzida: {x + 4*y^3 - 4*y, y^4 - y^2 + 1/16}
critério de Buchberger: ok
```

## Web e API JSON

`./bin/ara364 serve` sobe a ficha em `http://127.0.0.1:3640/` (só
localhost). O Maxima não traz sockets, então `src/web.py` é um
despachante mínimo: valida parâmetros e entrega página, gráfico e JSON
calculados pelo núcleo Maxima.

| Rota | Parâmetros | Exemplo de resposta |
| --- | --- | --- |
| `/` | — | ficha HTML com formulários |
| `/api/grafico.svg` | — | SVG gerado pelo núcleo |
| `/api/grobner` | `caso` 1–3 | `{"caso":1,"grobner":"x - y^2, y^3 - 1","colength":3,"dimensao":0,"criterio_buchberger":true}` |
| `/api/hilbert` | `a`,`b` 1–6 | `{"a":2,"b":2,"hilbert":"[1,2,1,0,0]","colength":4}` |
| `/api/divisao` | `ex`,`ey` 0–12 | `{"monomio":"x^3","resto":"1","pertence":false}` |

Parâmetro fora do intervalo → `400`; rota desconhecida → `404`;
método diferente de GET → `405`.

## Como o núcleo funciona

Um polinômio é uma lista de termos `[coeficiente, exp_x, exp_y]`
ordenada pela ordem monomial vigente (lex com x > y; grlex também é
suportada e testada). Sobre essa representação, `src/ara364.mac`
implementa normalização, soma/produto/potência, divisão multivariada,
S-polinômios, Buchberger com inter-redução (base reduzida mônica),
critério de Buchberger, monômios padrão e colength, dimensão de Krull
por conjuntos independentes dos termos líderes, função de Hilbert de
ideais monomiais, e os exemplos de radical/Nullstellensatz,
localização e Nakayama. Coeficientes são racionais exatos.

## Testes

```sh
make test
# 65/65 testes do núcleo Maxima passaram
# 10/10 testes de integração passaram
```

Os 65 testes do núcleo conferem aritmética, divisão (incluindo a
identidade f = Σqᵢgᵢ + r), S-polinômios, as três bases de Gröbner
âncora, ordens lex e grlex, colength, dimensão, Hilbert, radical,
localização, Nakayama — e cruzam o resultado com o pacote `grobner`
do Maxima: cada polinômio da base do pacote reduz a zero na nossa
base, e a nossa base reduzida está contida na dele. O
`assets/grafico.svg` é gerado pelo próprio núcleo (`make grafico`) e
conferido byte a byte nos testes e no CI.

## Estrutura

```text
bin/ara364               lançador (acha o maxima, gera driver, serve)
src/ara364.mac           núcleo em Maxima (toda a matemática)
src/web.py               despachante web mínimo (só 127.0.0.1)
tests/testes.sh          integração (versão, API, gráfico, página)
tools/make_gifs.py       gera demo.gif/print.png da saída real da demo
assets/logo.svg          etiqueta do almoxarifado
assets/grafico.svg       ficha gerada pelo núcleo
assets/demo.gif          demo animada (~14 s)
assets/print.png         print da demo
Makefile                 build/test/demo/grafico/serve/clean
```

## Ressalvas honestas

- Só duas variáveis (x, y) e coeficientes em ℚ; nada de corpos finitos
  nem de três ou mais variáveis.
- Buchberger é a versão didática, sem critérios de eliminação de pares
  (Buchberger 1/2, Gebauer–Möller): ótimo para os exemplos da ficha,
  lento para ideais grandes.
- A dimensão de Krull é calculada para k[x,y] via termos líderes da
  base de Gröbner — correta aqui, mas não é um cálculo geral de
  dimensão para anéis arbitrários.
- Localização e Nakayama são exemplos concretos conferidos por
  aritmética de polinômios, não uma teoria geral de módulos.
- Cada invocação sobe o Maxima do zero (~1 s); a API web herda esse
  custo por requisição.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
