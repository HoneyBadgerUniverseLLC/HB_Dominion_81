.PHONY: test demo
PYTHON ?= python3
test:
	$(PYTHON) -m unittest discover -s tests -v
demo:
	$(PYTHON) -m gateway.mock

.PHONY: native native-test
Z80ASM ?= z80asm
build/screen.inc: tools/build_p.py
	mkdir -p build
	$(PYTHON) tools/build_p.py --screen $@
build/monitor.bin: firmware/z80/monitor.asm build/screen.inc
	$(Z80ASM) -I build -o $@ firmware/z80/monitor.asm
build/DOMINION.P: build/monitor.bin tools/build_p.py
	$(PYTHON) tools/build_p.py --binary $< --output $@
native: build/DOMINION.P
native-test: native
	$(PYTHON) -c "import z80"
	$(PYTHON) -m unittest discover -s tests -p test_native.py -v
