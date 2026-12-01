.PHONY: install test testlong doc doc-pdf

install:
	python3 -m pip install --upgrade .

test:
	PYTHONPATH=. python3 -m sage.doctest applications/

testlong:
	PYTHONPATH=. python3 -m sage.doctest --long --warn-long 5 applications/

doc:
	cd docs && make html

doc-pdf:
	cd docs && make latexpdf
