.PHONY: audit sync review due pdfs test verify dashboard telemetry

audit:
	python3 scripts/test_gym.py
	python3 scripts/verify_chain.py
	python3 scripts/gym_audit_degree.py
	python3 scripts/build_dashboard.py --verify

sync:
	python3 scripts/gym_mnemonic.py sync
	python3 scripts/verify_chain.py
	python3 scripts/build_dashboard.py

review:
	python3 scripts/gym_fsrs.py review

due:
	python3 scripts/gym_fsrs.py due

dashboard:
	python3 scripts/build_dashboard.py

test:
	python3 scripts/test_gym.py

verify:
	python3 scripts/verify_chain.py

pdfs:
	make -C 00_ZITP_ADMIN_LATEX all

telemetry:
	python3 scripts/gym_telemetry.py
