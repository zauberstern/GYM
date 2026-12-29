.PHONY: all clean

PDFS = 01_program_guide.pdf 02_study_record.pdf 03_assessment_guide.pdf 04_methods_and_verification.pdf 05_advanced_courses.pdf

all: $(PDFS)

# courses.tex is generated from ../program.json so the PDFs cannot drift from it.
courses.tex: ../program.json ../scripts/build_handbook_data.py
	python3 ../scripts/build_handbook_data.py

%.pdf: %.tex handbook.sty courses.tex
	tectonic $<

clean:
	rm -f *.pdf *.aux *.log *.out *.toc
