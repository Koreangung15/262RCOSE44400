# 클라우드컴퓨팅 실습 2 보고서

실습 2의 모니터링 결과, 자원 통계 쿼리, ApacheBench 부하 실험 및 메모리 알람 실험을 정리한 보고서입니다. LaTeX 소스, 실험 스크립트, 결과 스크린샷을 함께 제공합니다.

보고서는 아래 빌드 방법에 따라 `main.pdf`로 생성할 수 있습니다.

## 프로젝트 구조

```text
Ex2_report/
├── README.md                  # 프로젝트 안내 및 빌드 방법
├── Makefile                   # PDF 빌드 및 임시 파일 정리
├── main.pdf                   # 빌드 시 생성되는 보고서 (Git 관리 제외)
├── tex/
│   ├── main.tex               # 보고서 진입점, 제목 및 작성자 정보
│   ├── style.tex              # 공통 서식
│   ├── overview.tex           # 실습 개요
│   ├── monitoring.tex         # 모니터링 시각화 자료
│   ├── query.tex              # 자원 통계 쿼리
│   ├── loads.tex              # ApacheBench 부하 실험
│   ├── memory_alert.tex       # 메모리 알람 조건 및 결과
│   ├── memory_experiment.tex  # 메모리 부하 실험
│   └── memory_script_code.tex # 메모리 부하 스크립트 원문 삽입
├── screenshots/               # 보고서에 사용한 실험 결과 이미지
├── experiment/
│   └── memory_load.py         # Linux VM 메모리 부하 실험 스크립트
└── build/                     # 빌드 시 생성되는 임시 파일 (Git 관리 제외)
```

## 보고서 빌드

GNU Make, `latexmk`, 한글 지원 패키지 `koTeX`를 포함한 TeX Live 환경이 필요합니다. 컴파일러는 pdfLaTeX를 사용하며, 문서에 사용되는 LaTeX 패키지는 `tex/style.tex`에 정의되어 있습니다.

`Makefile`이 있는 프로젝트 루트에서 실행합니다.

```bash
make
```

`make pdf`도 같은 작업을 수행합니다. `tex/main.tex`를 컴파일하여 `build/main.pdf`를 생성한 뒤, 프로젝트 루트의 `main.pdf`로 복사합니다. 기존 `main.pdf`가 있으면 새 빌드 결과로 덮어씁니다.

전체 빌드 로그는 `build/latexmk.log`에 저장됩니다. 빌드 실패 시 터미널에 로그의 마지막 60줄이 표시됩니다.

## 임시 파일 정리

```bash
make clean
```

`build/` 폴더를 삭제합니다. 완성된 `main.pdf`, LaTeX 소스 및 스크린샷은 유지됩니다.

## 실험 스크립트

`experiment/memory_load.py`는 Linux의 `/proc/meminfo`를 읽어 시스템 메모리 사용률을 약 65%까지 높이고 유지하는 스크립트입니다. 보고서의 메모리 부하 및 알람 실험에 사용했습니다.

`experiment/memory_load.py`를 실험 대상 Tencent Cloud Linux VM으로 옮긴 뒤, VM에서 스크립트가 있는 폴더로 이동하여 다음 명령을 실행합니다. `Ctrl+C`로 종료하면 할당한 메모리를 해제합니다.

```bash
python3 memory_load.py
```
