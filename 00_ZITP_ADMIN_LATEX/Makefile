.PHONY: all clean

all: 01_ZITP_Academic_Charter_and_Catalog.pdf 02_ZITP_Official_Transcript_and_Exams.pdf 03_ZITP_Hell_Weeks_and_Oral_Defense_Rubric.pdf 04_ZITP_Codex_Philosophia_Collegia_and_Gamification.pdf 05_ZITP_Yao_Class_Grand_Curriculum_and_Metaphysics.pdf

%.pdf: %.tex zitp_style.sty
	tectonic $<

clean:
	rm -f *.pdf *.aux *.log *.out *.toc
