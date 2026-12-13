# Changelog

## 1.0.0 — 2026-12-13

- Lançamento inicial do ARA 364: álgebra comutativa em Maxima,
  slogan "Ideais, sem resto".
- Núcleo próprio em `src/ara364.mac`: aritmética de polinômios em
  k[x,y] sobre ℚ (lex e grlex), divisão multivariada, S-polinômios,
  Buchberger com base reduzida mônica, critério de Buchberger,
  monômios padrão e colength, dimensão de Krull, função/série de
  Hilbert de ideais monomiais, radical/Nullstellensatz, localização
  e Nakayama em exemplos. O pacote `grobner` do Maxima só é usado
  nos testes, como conferência cruzada.
- Interface em ficha de inventário de armazém (papel kraft,
  etiquetas, verde-garrafa, carimbo RESTO ZERO) só em
  127.0.0.1:3640, com API JSON calculada pelo núcleo Maxima e
  despachante Python mínimo (o Maxima não traz sockets).
- 65 verificações no núcleo Maxima e 10 de integração, gráfico SVG
  gerado pelo próprio código e conferido byte a byte.
