"""Prepare two single-sided print passes from a PDF. No network or printing."""
import argparse
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.errors import PyPdfError


def split_pdf(source: Path, output: Path, reverse_even: bool = False) -> tuple[int, list[Path]]:
    """Create odd/even PDFs, padding an odd final sheet's back to keep stacks aligned."""
    with source.open("rb") as stream:
        reader = PdfReader(stream)
        if reader.is_encrypted:
            raise ValueError("不支持加密 PDF。请先用自己的 PDF 软件另存为未加密副本。")
        count = len(reader.pages)
        if count == 0:
            raise ValueError("PDF 没有可打印的页面。")
        passes = [("01-odd.pdf", list(range(0, count, 2)))]
        if count > 1:
            even = list(range(1, count, 2))
            if count % 2:
                even.append(None)
            passes.append(("02-even.pdf", even[::-1] if reverse_even else even))

        # Use a new folder so an old print job cannot be overwritten or mixed in.
        output.mkdir(parents=True, exist_ok=False)
        paths = []
        try:
            for name, indices in passes:
                path = output / name
                writer = PdfWriter()
                for index in indices:
                    if index is not None:
                        writer.add_page(reader.pages[index])
                    else:
                        last = reader.pages[-1]
                        box = last.cropbox
                        page = writer.add_blank_page(float(box.width), float(box.height))
                        page.rotation = last.rotation
                with path.open("xb") as target:
                    paths.append(path)
                    writer.write(target)
        except Exception:
            for path in paths:
                path.unlink(missing_ok=True)
            output.rmdir()
            raise
    return count, paths


def main() -> int:
    parser = argparse.ArgumentParser(description="拆分 PDF，供不支持自动双面的打印机分两次打印。")
    parser.add_argument("pdf", type=Path, help="原始 PDF 文件")
    parser.add_argument("-o", "--output", type=Path, help="尚不存在的输出目录")
    parser.add_argument("--reverse-even", action="store_true", help="将第二遍偶数页（含空白背面）整批倒序")
    args = parser.parse_args()
    output = args.output or args.pdf.with_name(f"{args.pdf.stem}-duplex")
    try:
        count, paths = split_pdf(args.pdf, output, args.reverse_even)
    except (OSError, ValueError, PyPdfError) as err:
        print(f"无法生成打印文件：{err}", file=sys.stderr)
        return 1
    print(f"原稿 {count} 页，预计使用 {(count + 1) // 2} 张纸。")
    print(f"第一遍：单面打印全部页面：{paths[0]}")
    if len(paths) > 1:
        if count % 2:
            print("第二遍含一张用于对齐的空白背面。请关闭跳过空白页。")
        print("等第一遍完全出纸。按你的打印机进纸方向翻纸并放回；首次请用 4 页试印。")
        print(f"第二遍：单面打印全部页面：{paths[1]}")
        print("两遍都不要再选奇偶页筛选、自动双面或驱动倒序。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
