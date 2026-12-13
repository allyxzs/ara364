#!/bin/sh
# Verificações de integração do ARA 364 (o núcleo matemático é
# testado dentro do Maxima, via `./bin/ara364 test`).
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$DIR"
falhas=0
total=0
confere() {
  total=$((total + 1))
  if [ "$2" != "$3" ]; then
    echo "FALHOU: $1 (obtido=$2 esperado=$3)"
    falhas=$((falhas + 1))
  fi
}
confere "versão" "$(./bin/ara364 --version)" "ARA 364 1.0.0"
confere "api-grobner caso 1" \
  "$(./bin/ara364 api-grobner 1 | grep -o '"colength":[0-9]*')" \
  '"colength":3'
confere "api-grobner caso 2" \
  "$(./bin/ara364 api-grobner 2 | grep -o '"colength":[0-9]*')" \
  '"colength":4'
confere "api-hilbert" \
  "$(./bin/ara364 api-hilbert 2 2 | grep -o '"hilbert":"[^"]*"')" \
  '"hilbert":"[1,2,1,0,0]"'
confere "api-divisao x^3" \
  "$(./bin/ara364 api-divisao 3 0 | grep -o '"resto":"[^"]*"')" \
  '"resto":"1"'
confere "grafico é o gerador Maxima" \
  "$(./bin/ara364 grafico | md5sum | cut -d' ' -f1)" \
  "$(md5sum assets/grafico.svg | cut -d' ' -f1)"
confere "grafico tem carimbo" \
  "$(grep -c 'RESTO ZERO' assets/grafico.svg)" "1"
confere "página tem formulário" \
  "$(./bin/ara364 pagina | grep -c '<form')" "3"
confere "página menciona ARA 364" \
  "$(./bin/ara364 pagina | grep -c 'ARA 364')" "2"
confere "demo tem carimbo" \
  "$(./bin/ara364 demo | grep -c 'RESTO ZERO')" "1"
echo "$((total - falhas))/$total testes de integração passaram"
[ "$falhas" -eq 0 ]
