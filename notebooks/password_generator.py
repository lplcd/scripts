# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "marimo==0.23.16",
# ]
# ///
import marimo

app = marimo.App()

with app.setup:
    import secrets
    import string

    import marimo as mo

    # 20文字・英大小+数字(62種)で約119bit。1Passwordの推奨に合わせた値で、
    # 同社は「90bitあれば現実的にどんな攻撃者でも到達不可能」としており、20文字はそれに余裕を持たせた水準
    # (https://1password.com/blog/how-long-should-my-passwords-be)
    PASSWORD_LENGTH = 20
    CHARSET = string.ascii_letters + string.digits


@app.cell
def _():
    mo.md("# Password Generator")
    return


@app.cell
def _():
    generate_button = mo.ui.button(label="Generate")
    generate_button
    return (generate_button,)


@app.cell
def _(generate_button):
    generate_button.value
    password = "".join(secrets.choice(CHARSET) for _ in range(PASSWORD_LENGTH))
    mo.md(f"```\n{password}\n```")
    return


if __name__ == "__main__":
    app.run()
