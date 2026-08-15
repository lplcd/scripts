# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "marimo==0.23.16",
# ]
# ///
import marimo

app = marimo.App()

with app.setup:
    import marimo as mo
    from datetime import datetime

    def parse_clock(text):
        try:
            parsed = datetime.strptime(text.strip(), "%H:%M")
        except ValueError:
            return None
        return parsed.hour * 60 + parsed.minute

    def parse_time_range(line):
        parts = line.strip().split("-")
        if len(parts) != 2:
            return None

        start = parse_clock(parts[0])
        end = parse_clock(parts[1])
        if start is None or end is None:
            return None

        # 開始と終了が同時刻の場合は「24時間」ではなく不正データとして扱う
        if end == start:
            return None
        # 終了が開始より前の時刻は、日を跨いだとみなす
        if end < start:
            end += 24 * 60
        return end - start


@app.cell
def _():
    mo.md("# Time Range Total")
    return


@app.cell
def _():
    text = mo.ui.text_area(
        placeholder="09:00-12:00\n13:00-17:30\n23:00-01:00",
        label="Time ranges (hh:mm-hh:mm, one per line)",
        rows=20,
    )
    text
    return (text,)


@app.cell
def _(text):
    lines = [line for line in text.value.splitlines() if line.strip()]

    valid_minutes = []
    invalid_lines = []
    for line in lines:
        minutes = parse_time_range(line)
        if minutes is None:
            invalid_lines.append(line)
        else:
            valid_minutes.append(minutes)

    total_minutes = sum(valid_minutes)
    hours, minutes = divmod(total_minutes, 60)

    blocks = [mo.md(f"**Total: {hours} hours {minutes} minutes**")]
    if invalid_lines:
        error_list = "\n".join(f"- `{line}`" for line in invalid_lines)
        blocks.append(mo.md(f"**Invalid lines:**\n{error_list}"))

    mo.vstack(blocks)
    return


if __name__ == "__main__":
    app.run()
