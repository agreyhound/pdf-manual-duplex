# PDF Manual Duplex

[简体中文](#pdf-手动双面打印助手)

Print double-sided on a printer that only prints one side at a time. This command-line tool splits a PDF into two files: print the odd-numbered pages first, reload the stack, then print the even-numbered pages. It processes your PDFs locally and never sends anything to the printer.

## Quick start

Requires Python 3.10 or later. Download or clone this repository, open a terminal in the project folder, and run:

```sh
python -m pip install -r requirements.txt
python duplex.py "document.pdf"
```

On macOS or Linux, use `python3` if `python` is not available. By default, the tool creates a new `document-duplex` folder containing `01-odd.pdf` and `02-even.pdf`. A one-page PDF only produces the first file. Use `-o "output-folder"` to choose a different folder; the tool won't overwrite an existing one.

## Calibrate with four pages first

1. Start with a test PDF clearly numbered 1 through 4. Print every page of `01-odd.pdf` in single-sided mode. Once both sheets are out, note which side faces up and which edge came out first.
2. Reload the stack and print every page of `02-even.pdf`. Check that pages 1 and 2 are on the same sheet, pages 3 and 4 are on the other, and both sides are upright.
3. If the pages are paired incorrectly, try regenerating the files with `--reverse-even` in a new output folder. If the back is upside down, change which edge goes into the tray first. The right orientation depends on your printer.

For both passes, select **all pages**, **single-sided**, and **one page per sheet**. Keep the printer's odd/even filtering and reverse-order settings off. For a multi-page document with an odd page count, the tool adds a blank back to keep the stack aligned. Turn off **Skip blank pages** if your printer offers it. Print one job at a time and test mixed paper sizes separately.

## Tests and limitations

Run `python -m unittest -v` to check the PDF output. The tests verify the split, page order, and blank-page handling, not how an individual printer feeds paper. Encrypted PDFs, direct printing, and batch queues are not supported.

Licensed under the [MIT License](LICENSE).

---

# PDF 手动双面打印助手

给没有自动双面的打印机准备两份 PDF：先打奇数页，等出纸后再翻纸，打偶数页。工具在本地处理文件，不联网、不上传，也不会替你发送打印作业。Windows、macOS、Linux 都可以运行命令行版。

## 快速开始

需要 Python 3.10 或更新版。把仓库下载到电脑后，在项目目录运行（macOS/Linux 如有需要，将 `python` 改成 `python3`）：

```sh
python -m pip install -r requirements.txt
python duplex.py "待打印.pdf"
```

输出到同名的 `待打印-duplex` 新目录：`01-odd.pdf` 和 `02-even.pdf`。单页文件只输出第一份。可以用 `-o "新目录"` 指定另一个新目录；不会覆盖已有目录。若试印发现第二遍页序相反，用 `--reverse-even` 重新生成到另一个新目录。

## 第一次怎么翻纸？

拿一份标了 **1、2、3、4** 的测试稿，先单面打第一份。记下纸张出纸时哪面朝上、哪条边先出来，再根据打印机进纸方式翻纸放回。第二遍结束后，确认 1/2 和 3/4 分别在同一张纸的正反面，而且字没有倒过来。页码配错先检查第二遍顺序，文字倒了先检查进纸边。不同打印机的翻法不一样。

两遍都选择**全部页面、单面、每张 1 页**，不要再开启奇偶筛选、驱动倒序或自动双面。原稿总页数为奇数时，第二份会补一页空白以保持纸堆对齐；请关闭跳过空白页。建议每次只处理一份文件，先用同尺寸纸张试印。

目前不支持加密文件、直接打印或批量队列。自动化测试检查 PDF 页序和空白背面，不代表已测试所有实体打印机或混合纸型。

## 测试

```sh
python -m unittest -v
```

代码采用 MIT 许可证，详见 [LICENSE](LICENSE)。
