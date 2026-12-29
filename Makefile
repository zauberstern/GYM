.PHONY: audit test verify verify-external anchor dashboard report week sync review due log live score pdfs register booking outcome

# Check everything a reader would want checked. Needs only Python 3.11+.
audit:
	python3 scripts/test_gym.py
	python3 scripts/gym_audit.py
	python3 scripts/build_dashboard.py --verify

test:
	python3 scripts/test_gym.py

verify:
	python3 scripts/verify_chain.py

# Re-check the record against outside servers: timestamps, beacon, archives and result issuers.
verify-external:
	python3 scripts/gym_proofs.py

# Timestamp the latest line if it was written offline.
anchor:
	python3 scripts/gym_anchor.py pending

# Commitment register: announce before the outcome is known.
register:
	python3 scripts/gym_commit.py list

# make booking COURSE=CLD-502 WHAT="AWS SAA-C03, Pearson VUE test centre" DUE=2027-03-14
booking:
	python3 scripts/gym_commit.py booking --course $(COURSE) --what "$(WHAT)" --due $(DUE)

# make outcome INDEX=14 RESULT=passed SCORE="742 of 1000"
outcome:
	python3 scripts/gym_commit.py outcome --index $(INDEX) --result $(RESULT) --score "$(SCORE)"

dashboard:
	python3 scripts/build_dashboard.py

report:
	python3 scripts/gym_telemetry.py

week:
	python3 scripts/gym_telemetry.py --week

# Cards: pull new Q/A notes into the deck, then review what is due.
sync:
	python3 scripts/gym_mnemonic.py sync
	python3 scripts/build_dashboard.py

review:
	python3 scripts/gym_fsrs.py review

due:
	python3 scripts/gym_fsrs.py due

# make log COURSE=CLD-502 MINUTES=50 ARTIFACT="VPC lab 3"
log:
	python3 scripts/gym_tracker.py log --course $(COURSE) --minutes $(MINUTES) --artifact "$(ARTIFACT)"

# make live COURSE=CLD-502 ARTIFACT="VPC lab 3"   (timer runs until Ctrl+C)
live:
	python3 scripts/gym_tracker.py live --course $(COURSE) --artifact "$(ARTIFACT)"

# make score COURSE=CLD-502 SCORE=47 MAX=65 SOURCE="Tutorials Dojo set 1"
score:
	python3 scripts/gym_tracker.py score --course $(COURSE) --score $(SCORE) --max $(MAX) --source "$(SOURCE)"

pdfs:
	$(MAKE) -C handbook all
	python3 scripts/build_dashboard.py
