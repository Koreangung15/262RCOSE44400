LATEXMK ?= latexmk

.PHONY: all pdf clean

all: pdf

# Rebuild to include newly added screenshots that previously had placeholders.
pdf:
	@command -v "$(LATEXMK)" >/dev/null 2>&1 || { \
		printf '%s\n' 'latexmk가 필요합니다. TeX Live와 latexmk를 설치해 주세요.' >&2; \
		exit 1; \
	}
	@mkdir -p build
	@$(LATEXMK) -cd -pdf -g -interaction=nonstopmode -halt-on-error -outdir=../build tex/main.tex >build/latexmk.log 2>&1 || { \
		printf '%s\n' 'PDF 빌드 실패. 전체 로그: build/latexmk.log' >&2; \
		tail -n 60 build/latexmk.log >&2; \
		exit 1; \
	}
	@cp -- build/main.pdf main.pdf
	@printf '%s\n' 'PDF 생성 완료: main.pdf (프로젝트 루트 기준)'

# Remove temporary build files; main.pdf, source and screenshots are retained.
clean:
	rm -rf -- build
