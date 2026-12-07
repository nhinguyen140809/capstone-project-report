# Report

Repo chứa source LaTeX của report capstone project. Mỗi khi branch `main` thay đổi, GitHub Actions compile lại report và cập nhật bản PDF mới nhất tại:

**PDF mới nhất:** https://github.com/nhinguyen140809/capstone-project-report/releases/download/latest/report.pdf

Submission/Release của từng giai đoạn được lưu tại trang [Releases](https://github.com/nhinguyen140809/capstone-project-report/releases), xem thêm mục [Tạo checkpoint cho từng giai đoạn](#tạo-checkpoint-cho-từng-giai-đoạn).

## Cấu trúc repo

```text
.
├── CLAUDE.md                 # quy tắc viết report và danh sách lệnh dành cho agent
├── .claude/skills/           # phương pháp cho từng loại việc của agent, kèm eval
├── main.tex                  # file gốc, ghép các phần của report theo thứ tự
├── metadata.tex              # tên đề tài, giai đoạn, thông tin người thực hiện, ngày tháng
├── glossary.tex              # chữ viết tắt và term (xem mục Glossary)
├── refs.bib                  # tài liệu tham khảo (biblatex + biber, style IEEE)
├── styles/
│   ├── preamble/             # phần được nạp vào preamble của report
│   │   ├── main.tex          # file duy nhất main.tex ở gốc input: nạp setup/ rồi macros/
│   │   ├── setup/            # thiết lập document
│   │   │   ├── main.tex      # nạp các file bên dưới đúng thứ tự
│   │   │   ├── language.tex      # font, encoding, ngôn ngữ, công thức, tên các mục tự sinh
│   │   │   ├── bibliography.tex  # biblatex
│   │   │   ├── floats.tex        # hình, bảng, caption, listing, TikZ
│   │   │   ├── layout.tex        # lề trang, giãn dòng, heading, mục lục
│   │   │   └── links.tex         # hyperref và PDF properties
│   │   └── macros/           # lệnh và environment cho các chapter
│   │       ├── main.tex      # nạp các file bên dưới đúng thứ tự
│   │       ├── usecase-table.tex # environment cho bảng use case specification
│   │       ├── uml-tikz.tex      # ký hiệu UML cho diagram vẽ bằng TikZ
│   │       ├── diagrams.tex      # macro \diagram và scale chung của diagram
│   │       ├── identifiers.tex   # ID đánh số: \newidentifier và \defid
│   │       ├── terms.tex         # macro \term và định dạng bảng glossary
│   │       └── people.tex        # khai báo và in tên sinh viên, giảng viên, do metadata.tex nạp
│   └── sequence.puml         # style chung của sequence diagram
├── frontmatter/              # trang bìa, lời cam đoan, lời cảm ơn, tóm tắt, glossary
│   └── attachments/          # các file PDF được include nguyên trang (phiếu giao đề tài, trang chữ ký)
├── chapters/
│   ├── 1-introduction/
│   │   ├── main.tex          # \chapter{...} và \input các section của chapter
│   │   ├── motivation.tex
│   │   ├── related-work/     # section gồm nhiều file
│   │   │   ├── main.tex      # \section{...} và \input các file con
│   │   │   └── ...
│   │   └── ...
│   ├── 2-theoretical-background/
│   └── ...
├── backmatter/
│   ├── appendix.tex          # mở môi trường appendices và \input từng appendix
│   └── project-management.tex
├── figures/                  # hình minh họa, chia folder theo chapter; file source nằm trong folder src/ của từng chapter
├── papers/                   # paper và bảng literature review, chỉ nằm trên máy (git ignore)
├── references/               # report tham khảo của các khóa trước, chỉ nằm trên máy (git ignore)
├── scripts/                  # ở gốc chỉ có các lệnh chạy trực tiếp
│   ├── build.py              # build report
│   ├── check.py              # chạy các check
│   ├── diagrams.py           # render diagram, check file draw.io
│   ├── format_latex.py       # format file .tex và .bib
│   ├── setup_tools.py        # cài công cụ
│   ├── lib/                  # code mà các lệnh dùng
│   │   ├── project.py        # đường dẫn và vị trí công cụ dùng chung
│   │   ├── report/           # đọc và format phần chữ của report: file .tex, ghi chú @need
│   │   ├── checks/           # các check mà check.py chạy
│   │   └── figures/          # đọc, check và render diagram; riêng draw.io nằm trong drawio/
│   ├── config/               # danh sách cài đặt và cấu hình check, gồm manifest npm của DBML renderer
│   ├── tests/                # chia theo lib/: checks/, figures/, report/; test cho lệnh và tài liệu ở gốc
│   └── ruff.toml             # cấu hình lint
├── .latexmkrc                # cấu hình build dùng chung cho local, VS Code và CI
├── tex-fmt.toml              # cấu hình format file LaTeX
├── .codespellrc              # cấu hình check spelling
├── .editorconfig             # cùng .gitattributes và .vscode/, xem mục Cấu hình editor và Git
├── CONTRIBUTING.md           # quy ước commit
└── .github/workflows/build.yml
```

Convention:

- Mỗi chương là một thư mục `chapters/<order>-<name>/`. File `main.tex` của chapter chứa lệnh `\chapter{}` và `\input` các section, mỗi section nằm trong một file riêng.
- Section gồm nhiều file có thư mục riêng, trong đó `main.tex` chứa lệnh `\section{}` và `\input` các file con; file bên ngoài chỉ `\input` `main.tex` này.
- Hình minh họa đặt trong `figures/<chapter name>/`. Preamble đã khai báo `\graphicspath{{figures/}}`, vì vậy đường dẫn trong `\includegraphics` chỉ cần tính từ `figures/`.
- Mọi đường dẫn trong `\input` và `\include` đều tính từ thư mục gốc của repo, kể cả khi lệnh nằm trong file của một chapter.
- Tên đề tài, giai đoạn, sinh viên, giảng viên và ngày tháng chỉ được khai báo tại `metadata.tex`. Trang bìa, các trang đầu và PDF properties đều lấy thông tin từ file này. Chẳng hạn, trước khi nộp giai đoạn 2, chỉ cần sửa `\newcommand{\reportphase}{Phase 2}` và `\reportdate` thay vì tìm và sửa từng vị trí.
- Mỗi người được khai báo một lần trong `metadata.tex` bằng `\newstudent` hoặc `\newperson`. Danh xưng trước tên giảng viên là học hàm; nếu không có học hàm thì ghi `Dr.` (tiến sĩ) hoặc `Mr.` (thạc sĩ). Khi viết tên giảng viên, dùng `\covername` (trang bìa), `\fullname` (trang chữ ký) hoặc `\drname` (đoạn văn) kèm key của người đó. Loại report trong đoạn văn được viết bằng `\reportkindintext`.
- Tên trường và khoa chỉ khai báo trong `glossary.tex`. Tên còn được nhắc lại thì dùng `\gls{...}` (lần đầu in đầy đủ, sau đó in tên tắt); chỗ chỉ cần tên đầy đủ, như trang bìa và trang chữ ký, thì dùng `\glsentrylong{...}`.
- Với hình vẽ bằng công cụ như draw.io hay Excalidraw, cần commit cả file source để có thể chỉnh sửa về sau (xem mục [Figures và file source của diagram](#figures-và-file-source-của-diagram)).
- Commit message theo Conventional Commits với tập `type` và `scope` riêng cho project, xem [CONTRIBUTING.md](CONTRIBUTING.md).

Ví dụ, để thêm chương 6 về evaluation:

```latex
% chapters/6-evaluation/main.tex
\chapter{Evaluation}
\input{chapters/6-evaluation/setup}
\input{chapters/6-evaluation/results}

% chapters/6-evaluation/results.tex
\section{Results}
\begin{figure}[H]
    \centering
    \includegraphics[width=0.8\linewidth]{evaluation/accuracy.pdf} % file tại figures/evaluation/accuracy.pdf
    \caption{Accuracy theo từng agent}
\end{figure}
```

Sau đó, thêm `\include{chapters/6-evaluation/main}` vào phần Chapters của `main.tex` tại vị trí tương ứng.

### Figures và file source của diagram

Khi compile bằng `pdflatex`, LaTeX chỉ nhận hình ở định dạng PDF, PNG và JPG. Diagram nên được export sang PDF vì đây là định dạng vector, phóng to không bị vỡ. Tuy nhiên, file export không thể chỉnh sửa lại, nên file source của diagram cần được commit kèm theo (nếu có) và đặt trong thư mục `src/` của thư mục hình tương ứng:

```text
figures/evaluation/
├── agent-workflow.pdf          # file export, dùng trong \diagram{evaluation/agent-workflow.pdf}
└── src/
    └── agent-workflow.drawio   # file source, mở bằng draw.io để chỉnh sửa, sau đó export ghi đè file PDF
```

Một số lưu ý khi export:

- draw.io: chọn **File > Export as > PDF** và tick **Crop** để PDF vừa khít diagram, không thừa lề trắng.
- Excalidraw: export PNG với tùy chọn **Embed scene**. File PNG này vẫn có thể mở lại bằng Excalidraw để chỉnh sửa, nên không cần lưu file source riêng. Cách này chỉ áp dụng cho hình đã có; diagram mới dùng công cụ ở mục [Diagram](#diagram).
- Không dùng trực tiếp file SVG vì `pdflatex` không đọc được định dạng này. Cần export sang PDF trước.
- Ảnh chụp màn hình không có file source, chỉ cần đặt file PNG trong `figures/<chapter name>/`.

## Install compiler

Report được compile bằng `pdflatex` (do sử dụng `vntex` và font encoding `T5`), phần tài liệu tham khảo dùng `biblatex` + `biber`, và `latexmk` tự động chạy đủ số lượt compile cần thiết. Cần cài đặt:

- Một bản phân phối TeX: MiKTeX hoặc TeX Live. Cả hai đều có sẵn `pdflatex`, `biber` và `latexmk`.
- Perl, vì `latexmk` là một script Perl. TeX Live trên macOS và Linux đã kèm Perl, riêng Windows cần cài thêm.
- Python 3.9 trở lên để chạy `scripts/build.py`.

### Windows

1. Cài đặt [MiKTeX](https://miktex.org/download). Trong quá trình cài, chọn **Install missing packages on-the-fly: Yes** để MiKTeX tự tải các package còn thiếu ở lần build đầu tiên. Nếu đã cài trước đó, bật lại tùy chọn này bằng lệnh:

   ```powershell
   initexmf --set-config-value=[MPM]AutoInstall=1
   ```

   Sau khi cài xong, mở **MiKTeX Console** và chạy **Check for updates** một lần.

2. Cài đặt [Strawberry Perl](https://strawberryperl.com/).

3. Mở một cửa sổ terminal mới để biến môi trường PATH được cập nhật.

Có thể dùng TeX Live thay cho MiKTeX bằng cách cài đặt theo [hướng dẫn của TeX Live](https://tug.org/texlive/windows.html). Bản này đã kèm sẵn Perl.

### macOS

Cài đặt [MacTeX](https://tug.org/mactex/) (bản đầy đủ, dung lượng khoảng 5 GB) hoặc cài qua Homebrew:

```bash
brew install --cask mactex-no-gui
```

### Linux

Trên Ubuntu/Debian, cài đặt các package cần thiết bằng lệnh:

```bash
sudo apt install texlive-latex-extra texlive-lang-other texlive-bibtex-extra texlive-fonts-recommended texlive-science biber latexmk
```

Nếu quá trình build vẫn báo thiếu package, có thể cài `texlive-full` để có đầy đủ mọi package.

### Verify installation

```bash
latexmk -v
perl -v
biber --version
```

Nếu cả ba lệnh đều in ra version thì việc install đã hoàn tất.

## Hướng dẫn cho agent

[`CLAUDE.md`](CLAUDE.md) chứa quy tắc viết report và danh sách lệnh; agent đọc file này trong mọi phiên làm việc. Phương pháp cho từng loại việc nằm trong các skill tại `.claude/skills/`, được load khi công việc phù hợp:

| Skill | Dùng cho |
|---|---|
| `textbook-writing` | Viết, sửa và review text của report |
| `requirements-writing` | Requirement, use case và traceability |
| `design-writing` | Chương system design và các quyết định thiết kế |
| `citing-sources` | Tìm và kiểm tra nguồn, so sánh related work |
| `uml-diagrams` | Mọi diagram |

Mỗi skill có ba eval trong folder `evals/`. Eval không được load khi làm việc bình thường; chỉ cần chạy khi muốn đánh giá lại một skill sau khi sửa.

## Cài đặt công cụ của project

Ngoài bản phân phối TeX và Perl, repo khai báo toàn bộ dependency còn lại trong các file sau, tương tự `package.json` của Node.js:

| File | Nội dung | Nơi cài |
|---|---|---|
| `scripts/config/requirements.txt` | Python package (`PyMuPDF`, `codespell`, `ruff`) | `.venv/` |
| `scripts/config/tools.json` | Phiên bản và checksum của PlantUML và `tex-fmt`; cấu hình của các check | `.tools/` |
| `scripts/config/dbml/package.json`, `package-lock.json` | Phiên bản và checksum của DBML renderer (npm) | `.tools/` |
| `scripts/config/tex-packages.txt` | TeX package, cài bằng `tlmgr` | bản TeX trên máy |

Các lệnh `python3 ...` trong README được viết cho macOS và Linux; trên Windows, thay `python3` bằng `python`.

Mỗi máy chỉ cần chạy một lần:

```bash
python3 scripts/setup_tools.py            # cài tất cả
python3 scripts/setup_tools.py --no-tex   # bỏ qua TeX package
```

Chạy lại lệnh này sau khi một trong các file trên thay đổi. PlantUML cần Java, DBML renderer cần Node.js (có `npm`), còn việc export file `.drawio` cần ứng dụng draw.io; ba phần mềm này được cài thủ công. Nếu bản TeX không có `tlmgr` (ví dụ TeX Live cài bằng `apt`), script chỉ thông báo để cài package bằng trình quản lý của bản phân phối.

## Diagram

Sequence diagram được viết bằng PlantUML, database diagram được viết bằng DBML, các diagram còn lại được vẽ bằng draw.io. Source đặt tại `figures/<chapter name>/src/`, file PDF export đặt tại `figures/<chapter name>/`, và cả hai đều được commit.

- PlantUML: mỗi file `.puml` bắt đầu bằng `!include ../../../styles/sequence.puml`. `scripts/build.py` render lại các file đã thay đổi. Extension LaTeX Workshop gọi trực tiếp `latexmk` nên không render; sau khi sửa file `.puml`, cần chạy `python3 scripts/diagrams.py`.
- DBML: `scripts/build.py` render file `.dbml` giống file `.puml`. Layout do renderer tự sắp từ trái sang phải; dấu `?` của quan hệ optional không được vẽ (cột không có `(!)` đã thể hiện điều đó), note không được vẽ và màu trong source bị thay bằng màu xám. Toàn bộ schema không vừa một trang, do đó mỗi file chỉ chứa một số bảng và các cột mà phần chữ cần đến.
- draw.io: export bằng `drawio -x -f pdf --crop -o <file>.pdf <file>.drawio`.
- `python3 scripts/diagrams.py --check <file>.drawio` check riêng một file draw.io; `python3 scripts/diagrams.py --force` render lại toàn bộ file `.puml` và `.dbml`.
- Trong LaTeX, mọi diagram được include bằng `\diagram{<chapter name>/<name>.pdf}`. Macro này dùng một scale chung nên chữ của mọi diagram có cùng cỡ khi in (khoảng 9 pt); không đặt `width` cho diagram. Diagram quá khổ cần được tách thành nhiều hình.

## Glossary

Chữ viết tắt và term quan trọng được khai báo trong `glossary.tex`, theo cách tương tự `refs.bib`:

```latex
\newacronym[description={<giải thích ngắn>}]{llm}{LLM}{Large Language Model}
\newglossaryentry{router}{name={intent router}, description={<giải thích ngắn>}}
```

Trong text, dùng `\gls{llm}`, `\glspl{llm}` (số nhiều) hoặc `\Gls{llm}` (đầu câu). Lần dùng đầu tiên của chữ viết tắt tự in kèm dạng đầy đủ. Bảng glossary ở phần đầu report chỉ liệt kê những entry được dùng, tự sort theo thứ tự ABC, được đánh số `Table 0.1` và có dòng "(continued)" ở các trang tiếp theo. Việc sort diễn ra ngay trong LaTeX nên không cần thêm bước build.

## Format file LaTeX

File `.tex` được format theo hai bước: `scripts/lib/report/sentences.py` đặt mỗi câu trên một dòng, sau đó [`tex-fmt`](https://github.com/WGUNDERWOOD/tex-fmt) (cấu hình tại `tex-fmt.toml`) chỉnh indentation và dòng trống. File `.bib` chỉ qua bước thứ hai. Một dòng mới được LaTeX hiểu như khoảng trắng nên PDF không thay đổi, còn diff chỉ hiển thị những câu đã sửa.

Comment, môi trường verbatim, dòng của bảng và định nghĩa macro được giữ nguyên. Dòng không được ngắt theo độ rộng; trong VS Code, câu dài được wrap trên màn hình.

```bash
python3 scripts/format_latex.py                         # các file đã thay đổi so với commit cuối
python3 scripts/format_latex.py chapters/<name>/x.tex   # một số file
python3 scripts/format_latex.py --all                   # toàn bộ file
python3 scripts/format_latex.py --check                 # chỉ liệt kê file cần format
```

- Folder `styles/` không được format: `tex-fmt` xuống dòng quanh `\begin` và `\end`, mà một dòng mới bên trong định nghĩa macro được in ra thành khoảng trắng. Với một dòng như vậy ở file khác, thêm `% tex-fmt: skip` vào cuối dòng; với cả một block, đặt block giữa `% tex-fmt: off` và `% tex-fmt: on`.
- Không viết `\begin{verbatim}` bên trong comment: `tex-fmt` coi đó là đầu môi trường verbatim và không chỉnh indentation cho phần còn lại của file.
- VS Code format file `.tex` khi lưu thông qua LaTeX Workshop. Cấu hình này gọi lệnh `python3`, vì vậy trên Windows lệnh `python3` cần có trong `PATH`.
- `--all` sửa rất nhiều file cùng lúc. Chỉ nên chạy khi không còn branch nào đang chỉnh các file đó, để tránh conflict.

## Đánh dấu nội dung còn thiếu

Chỗ cần nội dung, lý do, số liệu, nguồn hoặc quyết định mà chưa có căn cứ được đánh dấu bằng một khối comment `@need` đặt ngay phía trên. Vì là comment, khối này không xuất hiện trong PDF.

```latex
% @need reminder-schedule
% kind: reason
% priority: high
% need: why reminders are sent once a day
% why: without it the reader cannot judge the choice
% ask: Is the daily schedule a limit of the mail service or a choice of the team?
% suggest: a due date has no time of day (not confirmed)
% answer:
% @end
```

Field bắt buộc là `kind`, `priority`, `need`, `why` và `ask`; field tuỳ chọn là `cover`, `suggest`, `draft`, `checked`, `owner` và `answer`.

Người trả lời điền vào `answer:`; sau đó nội dung được viết từ câu trả lời và khối được xoá. Ý nghĩa của từng field nằm trong mục "Missing content" của `CLAUDE.md`, còn danh sách field và giá trị hợp lệ được khai báo trong `scripts/config/tools.json`.

```bash
python3 scripts/check.py notes open   # báo khối viết sai và liệt kê khối đang chờ, ưu tiên cao trước
python3 scripts/check.py --notes      # in đầy đủ mọi field
```

## Kiểm tra quy tắc của report

```bash
python3 scripts/check.py                          # chạy toàn bộ
python3 scripts/check.py terms diagrams           # chạy một số check
python3 scripts/check.py --uses "intent router"   # liệt kê nơi một term xuất hiện
```

| Check | Nội dung |
|---|---|
| `terms` | Term được dùng trước chỗ định nghĩa bằng `\term{...}`; bỏ qua các file không phải nội dung của report (bìa, trang chữ ký, lời cam đoan, lời cảm ơn) trong `terms` của `scripts/config/tools.json` |
| `identifiers` | ID (FR, NFR, UC, RQ, EQ) gõ tay thay vì dùng `\defid` và `\ref` |
| `abbreviations` | Chữ viết tắt có trong glossary nhưng được gõ tay thay vì dùng `\gls` (chỉ cảnh báo) |
| `undeclared` | Chữ viết tắt được gõ tay mà `glossary.tex` chưa khai báo: từ có ít nhất hai chữ in hoa và không có hai chữ thường liền nhau. Mỗi chữ báo một lần ở nơi xuất hiện đầu tiên; bỏ qua code, công thức và các file, chữ nằm trong `undeclared_abbreviations` của `scripts/config/tools.json` (chỉ cảnh báo) |
| `requirements` | Từ mơ hồ (`fast`, `appropriate`) và danh sách bỏ ngỏ (`such as`, `etc`) trong dòng FR, NFR; danh sách từ nằm trong `scripts/config/tools.json` (chỉ cảnh báo) |
| `notes` | Khối `@need` viết sai: thiếu field, field lạ, giá trị không hợp lệ, trùng tên, không đóng bằng `@end` |
| `open` | Khối `@need` đang chờ câu trả lời hoặc chờ viết nội dung (chỉ cảnh báo) |
| `floats` | Figure, table không được refer trong text |
| `bibliography` | Entry trong `refs.bib` không được cite (chỉ cảnh báo) |
| `diagrams` | Style, kích thước và file export của diagram |
| `labels` | Từ không chính xác (`manage`, `data`, `etc`) trong label của file `.drawio` và `.puml`; danh sách từ gồm `requirement_wording` và `label_wording` trong `scripts/config/tools.json` (chỉ cảnh báo) |
| `fonts` | Chữ quá nhỏ trong `main.pdf`: dưới 9 pt trong diagram, dưới 8 pt ở phần còn lại (cần build trước) |
| `spelling` | Lỗi chính tả và spelling British (`codespell`, cấu hình tại `.codespellrc`) |
| `format` | File `.tex`, `.bib` chưa được format bằng `scripts/format_latex.py` (chỉ cảnh báo) |
| `latex` | Cảnh báo của `chktex` (chỉ cảnh báo) |

Danh sách check chỉ cảnh báo nằm trong `warning_only_checks` của `scripts/config/tools.json`. ID được khai báo trong bảng bằng `\defid{fr}{login}` (in ra số tiếp theo, ví dụ FR-01) và được cite bằng `\ref{fr:login}`.

Sau khi sửa script trong `scripts/`, cần format, lint (cấu hình tại `scripts/ruff.toml`) và chạy test. Trên Windows, thay `.venv/bin/python` bằng `.venv\Scripts\python.exe`.

```bash
.venv/bin/python -m ruff format scripts
.venv/bin/python -m ruff check scripts
.venv/bin/python -m unittest discover -s scripts/tests -t scripts
```

Cách mở rộng:

- **Thêm một check:** viết hàm trong `scripts/lib/checks/` nhận thư mục gốc của repo và trả về danh sách lỗi, ghi một dòng docstring làm mô tả (hiển thị trong `check.py --help`), khai báo trong `CHECKS` của `scripts/check.py` và thêm một dòng vào bảng trên.
- **Thêm một loại diagram:** viết module trong `scripts/lib/figures/` theo mô tả ở đầu `scripts/lib/figures/kinds.py` và khai báo trong file đó: `KINDS`, hoặc `RENDERED` nếu build cần render loại đó.

## Cấu hình editor và Git

| File | Tác dụng |
|---|---|
| `.editorconfig` | Encoding, line ending và indentation dùng chung cho mọi editor |
| `.gitattributes` | Line ending là LF trên mọi máy; PDF và ảnh được xử lý như file binary |
| `.vscode/extensions.json` | Các extension được VS Code đề xuất cài khi mở repo |
| `.vscode/settings.json` | Cấu hình LaTeX Workshop; file `.tex` và script Python được format khi lưu |

## Compile trên máy local

Các lệnh dưới đây chạy từ thư mục gốc của repo. Trên macOS và Linux, thay `python` bằng `python3`.

```bash
python scripts/build.py          # build một lần, tạo main.pdf tại thư mục gốc
python scripts/build.py watch    # tự động build lại mỗi khi lưu file, nhấn Ctrl+C để stop
python scripts/build.py clean    # xóa thư mục build/ và main.pdf
```

File PDF được tạo tại `main.pdf` ở thư mục gốc để dễ tìm, còn các file trung gian trong quá trình compile (`.aux`, `.log`, `.bbl`, ...) nằm trong `build/` để source tree không lẫn các file sinh ra. Cả hai đều đã được đưa vào `.gitignore`.

Khi compile lỗi, script in ra các dòng lỗi kèm tên file và số dòng, ví dụ `chapters/1-introduction/goals.tex:12: Undefined control sequence`. Log đầy đủ nằm tại `build/main.log`.

Build cũng được xem là failed khi có `\ref` hoặc `\cite` không resolve được (hiển thị thành "??" trong PDF), label bị định nghĩa trùng, hoặc ký tự không có trong font. Khi đó PDF vẫn được tạo, nhưng cả script lẫn CI đều báo lỗi để những lỗi này không lọt vào submission. Ví dụ, nếu dùng `\cite{wang2024}` trong khi `refs.bib` không có key `wang2024`, script sẽ in ra `Citation 'wang2024' on page 12 undefined`.

Các option không thuộc script sẽ được chuyển nguyên cho `latexmk`. Ví dụ, để build lại từ đầu dù không có file nào thay đổi:

```bash
python scripts/build.py build -g
```

Lần build đầu tiên trên MiKTeX sẽ mất nhiều thời gian hơn do phải tải package.

### Sử dụng VS Code

Cài đặt extension [LaTeX Workshop](https://marketplace.visualstudio.com/items?itemName=James-Yu.latex-workshop). File `.vscode/settings.json` đã cấu hình recipe `latexmk (latexmkrc)` và output dir là thư mục gốc của repo. Nhờ đó, mỗi khi lưu file, extension build theo đúng cấu hình của script và hiển thị PDF ở tab bên cạnh.

### Vì sao cấu hình build nằm trong `.latexmkrc`

`latexmk` tự động đọc file `.latexmkrc` trong working directory, vì vậy script, VS Code và CI đều build với cùng một cấu hình: dùng `pdflatex` và `biber`, xuất PDF ra thư mục gốc và đặt file trung gian vào `build/`. Khi cần thay đổi cách build, chỉ cần sửa file này.

Ngoài ra, file này tạo sẵn folder tree bên trong `build/`. Lệnh `\include{chapters/1-introduction/main}` ghi file `.aux` vào `build/chapters/1-introduction/`. `pdflatex` của MiKTeX tự tạo thư mục này, nhưng `pdflatex` của TeX Live (dùng trên CI, macOS và Linux) thì không, dẫn đến lỗi `I can't write on file`. Tương tự, TeX Live không hỗ trợ option `-aux-directory` để tách file trung gian khỏi PDF, nên `.latexmkrc` bật `$emulate_aux`: `latexmk` build toàn bộ vào `build/`, sau đó copy PDF ra thư mục gốc.

## CI/CD

Workflow `.github/workflows/build.yml` compile report bằng TeX Live bản mới nhất trong Docker ([xu-cheng/latex-action](https://github.com/xu-cheng/latex-action)) và dùng chung `.latexmkrc` với môi trường local. Trước khi compile, workflow render lại toàn bộ diagram PlantUML và DBML. Sau khi đã publish PDF, workflow chạy lint và test của các script, rồi chạy `scripts/check.py`; nếu một bước có lỗi, lần chạy được đánh dấu failed nhưng PDF vẫn được publish.

Repo chỉ có một source và build ra một file PDF, trong khi project được nộp theo nhiều giai đoạn. Vì vậy, CI tạo ra ba loại PDF, khác nhau ở commit được build và thời gian lưu trữ:

- **Bản mới nhất của main:** luôn là file PDF của commit mới nhất trên `main` và được ghi đè mỗi khi `main` thay đổi. Dùng để đọc phiên bản hiện tại.
- **Bản checkpoint:** File PDF được chốt tại một thời điểm, chẳng hạn lúc nộp giai đoạn 1. Bản này không bị ghi đè và không hết hạn, kể cả khi giai đoạn 2 tiếp tục được viết trên `main`.
- **Bản xem nhanh:** File PDF của một pull request, một branch hoặc một lần chạy thủ công. Bản này tự động bị xóa sau 7 đến 30 ngày.

| Event | PDF location | Storage duration |
|---|---|---|
| Push hoặc merge vào `main` | `report.pdf` trong prerelease `latest` | Đến lần build `main` tiếp theo |
| Publish một release, ví dụ tag `phase-1` | `report-phase-1.pdf` trong release đó | Vĩnh viễn |
| Mở hoặc cập nhật pull request | Artifact `report-pr<PR number>-<commit>.pdf` | 7 ngày |
| Chạy thủ công bằng **Run workflow** trong tab Actions | Artifact `report-<branch>-<commit>.pdf` | 30 ngày |

Mọi file PDF do CI build đều ghi nguồn build, commit và thời điểm build vào field **Subject** trong PDF properties mà không in lên trang nào. Nhờ đó, ngay cả sau khi đã tải về máy (kể cả `report.pdf` của `latest`), vẫn có thể biết file PDF được build từ đâu bằng cách mở **File > Properties** trong application đọc PDF (trên Chrome và Edge là **Document properties**). Ví dụ:

```text
Subject: main, commit a1b2c3d, build 2026-10-12 08:30 UTC
Subject: phase-1, commit 9f8e7d6, build 2026-11-05 02:14 UTC
Subject: PR 12, commit 4c5d6e7, build 2026-10-20 15:02 UTC
```

File PDF build trên máy local không có field này.

Mỗi lần push vào `main` cũng tạo thêm một artifact, được lưu trong 30 ngày. Link đến mọi file PDF của một lần chạy action đều nằm trong phần summary của lần chạy đó (tab **Actions**, chọn lần chạy tương ứng). Artifact được upload dưới dạng file PDF. Nếu compile lỗi, CI upload thêm artifact `build-log` để tra cứu vị trí lỗi.

### Tải bản PDF mới nhất của main

Mỗi lần build, CI dời tag `latest` sang commit mới nhất của `main` và ghi đè file `report.pdf` trong release này. Có hai cách tải:

- Qua link cố định: `https://github.com/nhinguyen140809/capstone-project-report/releases/download/latest/report.pdf`. Nếu repo ở chế độ private, người tải cần đăng nhập GitHub và có quyền đọc repo.
- Qua GitHub CLI:

  ```bash
  gh release download latest --repo nhinguyen140809/capstone-project-report --pattern report.pdf --clobber
  ```

Commit và thời điểm build của bản hiện tại được ghi trong phần notes của release, hiển thị ngay dưới tên release **Latest build of main** tại trang **Releases** (hoặc xem bằng lệnh `gh release view latest`). Release này được đánh dấu là prerelease để nhãn **Latest** trên trang repo luôn chỉ đến bản nộp chính thức gần nhất.

### Tạo checkpoint cho từng giai đoạn

Mỗi checkpoint là một GitHub Release. Một release gắn với một tag, và tag trỏ đến đúng một commit. Khi release được publish, CI build commit đó và đính kèm file PDF vào release.

Ví dụ, khi nộp giai đoạn 1:

1. Trên trang repo, chọn **Releases** ở cột bên phải, sau đó chọn **Draft a new release**.
2. Tại **Choose a tag**, nhập `phase-1` và chọn **Create new tag: phase-1 on publish**. Để **Target** là `main`, hoặc chọn branch chứa phiên bản cần nộp.
3. Điền title (ví dụ `Giai đoạn 1`) và ghi chú nếu cần, sau đó chọn **Publish release**.
4. Sau vài phút, khi CI chạy xong, release sẽ có thêm file `report-phase-1.pdf` với link cố định:

   ```text
   https://github.com/nhinguyen140809/capstone-project-report/releases/download/phase-1/report-phase-1.pdf
   ```

Sau khi tạo checkpoint, giai đoạn 2 tiếp tục được viết trên `main` mà không ảnh hưởng đến PDF của `phase-1`. Khi nộp giai đoạn 2, lặp lại các bước trên với tag `phase-2`. Tất cả checkpoint đều được liệt kê tại trang **Releases**, người cần xem bản nộp của giai đoạn nào có thể tải trực tiếp tại đây.

Có thể thực hiện thao tác tương tự từ terminal bằng GitHub CLI:

```bash
gh release create phase-1 --target main --title "Giai đoạn 1" --notes "Submission giai đoạn 1"
```

Nếu cần chỉnh sửa bản giai đoạn 1 sau khi đã nộp, không nên sửa release cũ mà nên tạo release mới với tag khác, ví dụ `phase-1-rev2`, để giữ nguyên bản đã nộp. Tên tag không được chứa khoảng trắng, nên dùng kebab-case.

### Xem nhanh PDF của một branch

Cách này không cần tạo release:

1. Vào tab **Actions** và chọn workflow **Build PDF** ở cột bên trái.
2. Chọn **Run workflow**, chọn branch (hoặc tag) tại ô **Use workflow from**, sau đó chọn **Run workflow**.
3. Khi workflow chạy xong, mở lần chạy đó. Link tải PDF nằm trong phần summary và mục **Artifacts** bên dưới.

File PDF này tự động bị xóa sau 30 ngày. Nếu cần lưu trữ lâu dài, hãy tạo checkpoint như hướng dẫn ở mục trên.
