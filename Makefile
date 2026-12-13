.PHONY: build test demo grafico serve clean

build:
	chmod +x bin/ara364
	./bin/ara364 --version

test: build
	./bin/ara364 test
	sh tests/testes.sh

demo: build
	./bin/ara364 demo

grafico: build
	./bin/ara364 grafico > assets/grafico.svg

serve: build
	./bin/ara364 serve

clean:
	rm -rf build
