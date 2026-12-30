.PHONY: all clean

PDFS = 01_program_guide.pdf 02_study_record.pdf 03_assessment_guide.pdf 04_methods_and_verification.pdf 05_advanced_courses.pdf 06_problem_sets.pdf 07_answer_keys.pdf

all: $(PDFS)

# courses.tex is generated from ../program.json so the PDFs cannot drift from it.
courses.tex: ../program.json ../scripts/build_handbook_data.py $(wildcard ../literature/*.json)
	python3 ../scripts/build_handbook_data.py

# The problem sets and keys are generated from ../literature so a problem is typed in once.
reading_sets.tex reading_keys.tex: $(wildcard ../literature/*.json) ../program.json ../scripts/build_reading.py
	python3 ../scripts/build_reading.py

06_problem_sets.pdf: reading_sets.tex
07_answer_keys.pdf: reading_keys.tex

%.pdf: %.tex handbook.sty courses.tex
	tectonic $<

clean:
	rm -f *.pdf *.aux *.log *.out *.toc
