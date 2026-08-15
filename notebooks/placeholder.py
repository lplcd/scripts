# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "marimo==0.23.16",
# ]
# ///
import marimo

__generated_with = "0.23.16"
app = marimo.App()

with app.setup:
    import marimo as mo


@app.cell
def _():
    mo.md("# placeholder")
    return


if __name__ == "__main__":
    app.run()
