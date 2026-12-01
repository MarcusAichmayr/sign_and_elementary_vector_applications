.PHONY: install test testlong doc doc-pdf

install:
	sage -pip install --upgrade .

test:
	PYTHONPATH=. sage -t applications/

testlong:
	PYTHONPATH=. sage -t --long --warn-long 5 applications/

doc:
	cd docs && make html

doc-pdf:
	cd docs && make latexpdf
