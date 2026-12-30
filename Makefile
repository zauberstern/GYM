.PHONY: audit test verify verify-external anchor trace replays dashboard report week sync review due log live score pdfs register booking outcome reading reading-next reading-build sit sat mixed viva syllabus

# Check everything a reader would want checked. Needs only Python 3.11+.
audit:
	python3 scripts/test_gym.py
	python3 scripts/gym_audit.py
	python3 scripts/build_reading.py --verify
	python3 scripts/build_dashboard.py --verify

test:
	python3 scripts/test_gym.py

verify:
	python3 scripts/verify_chain.py

# Re-check the record against outside servers: timestamps, beacon, archives and result issuers.
verify-external:
	python3 scripts/gym_proofs.py

# Timestamp the latest line if the network dropped while it was written. Works for ten minutes after the line.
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
	python3 scripts/build_reading.py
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

# make trace COURSE=DBS-701 ARTIFACT="WAL record format" WATCH=path/to/file.rs
# Samples the file every 30 s and keeps a replayable history of its edits (until Ctrl+C).
trace:
	python3 scripts/gym_watch.py --replay --course $(COURSE) --artifact "$(ARTIFACT)" --watch $(WATCH)

# Check every edit replay and its checkpoints.
replays:
	python3 scripts/gym_replay.py verify

# make score COURSE=CLD-502 SCORE=47 MAX=65 SOURCE="Tutorials Dojo set 1"
score:
	python3 scripts/gym_tracker.py score --course $(COURSE) --score $(SCORE) --max $(MAX) --source "$(SOURCE)"

pdfs:
	$(MAKE) -C handbook all
	python3 scripts/build_dashboard.py

# Reading: every core source is split into units, and each unit has a closed-book test.
# Where each source stands, and what is due.
reading:
	python3 scripts/gym_reading.py status

reading-next:
	python3 scripts/gym_reading.py next

# Rebuild reading/ and the two problem-set volumes from literature/*.json.
reading-build:
	python3 scripts/build_reading.py

# make sit UNIT=DBS-701/petrov/u01          (prints the form the beacon picked; close the book first)
sit:
	python3 scripts/gym_reading.py sit $(UNIT)

# A sitting done on paper, typed in afterwards. It is self-reported and earns no XP.
# make sat UNIT=DBS-701/petrov/u01 FORM=A SCORE=13 MINUTES=40 PREDICTED=70 MISSED=a2,explain
sat:
	python3 scripts/gym_reading.py log $(UNIT) --form $(FORM) --score $(SCORE) --minutes $(MINUTES) --predicted $(PREDICTED) --missed "$(MISSED)"

# make mixed COURSE=DBS-701                 (six problems drawn across the units already passed)
mixed:
	python3 scripts/gym_reading.py mixed $(COURSE)

# make viva COURSE=DBS-701                  (questions for the recorded defence, drawn from the units)
viva:
	python3 scripts/gym_reading.py viva $(COURSE)

# Put the hash of the problem bank on the commitment register. Run once after the bank changes.
syllabus:
	python3 scripts/gym_commit.py syllabus
