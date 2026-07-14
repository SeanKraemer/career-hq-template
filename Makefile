# requires GNU make (the macOS default /usr/bin/make)
SHELL := /bin/bash

.PHONY: resume cover new app clean help

help:
	@echo "make resume                       compile resume/resume.pdf (must be 1 page)"
	@echo "make cover                        refresh class copy + compile cover-letter/cover-letter.pdf"
	@echo "make new NAME=company-role        scaffold applications/company-role from masters"
	@echo "make app DIR=applications/x       compile a tailored application (resume must be 1 page)"
	@echo "make clean                        remove LaTeX intermediates"

# Page check uses pdfinfo (poppler) — it reads the actual file. mdls is NOT a
# safe fallback: Spotlight indexes asynchronously, so it returns "(null)" or a
# stale count for just-written PDFs.
define check_one_page
p=$$(pdfinfo $(1) 2>/dev/null | awk '/^Pages:/{print $$2}'); \
[ -n "$$p" ] || { echo "ERROR: pdfinfo not found (brew install poppler) — cannot verify page count"; exit 1; }; \
if [ "$$p" != "1" ]; then echo "FAIL: $(1) is $$p pages (must be 1)"; exit 1; fi; \
echo "OK: $(1) is 1 page"
endef

resume:
	cd resume && tectonic resume.tex
	@$(call check_one_page,resume/resume.pdf)

cover:
	cp -p resume/resume.cls cover-letter/resume.cls
	cd cover-letter && tectonic cover-letter.tex

new:
ifndef NAME
	$(error Usage: make new NAME=company-role (lowercase kebab-case))
endif
	@test ! -e applications/$(NAME) || { echo "ERROR: applications/$(NAME) already exists — refusing to overwrite a tailored application (use NAME=$(NAME)-2 to reapply)"; exit 1; }
	mkdir -p applications/$(NAME)
	cp applications/_template/jd.md applications/_template/notes.md applications/$(NAME)/
	cp resume/resume.tex resume/resume.cls cover-letter/cover-letter.tex applications/$(NAME)/
	@echo "Created applications/$(NAME) — fill jd.md, tailor resume.tex and cover-letter.tex, then: make app DIR=applications/$(NAME)"

app:
ifndef DIR
	$(error Usage: make app DIR=applications/company-role)
endif
	@! grep -qE 'Example Company|\[Why this company|\[The 2--3 proof points' $(DIR)/cover-letter.tex || { echo "FAIL: $(DIR)/cover-letter.tex still contains template placeholders — tailor it first"; exit 1; }
	cd $(DIR) && tectonic resume.tex && tectonic cover-letter.tex
	@$(call check_one_page,$(DIR)/resume.pdf)

clean:
	find resume cover-letter applications \( -name "*.aux" -o -name "*.log" -o -name "*.fls" -o -name "*.fdb_latexmk" -o -name "*.synctex*" \) -delete
