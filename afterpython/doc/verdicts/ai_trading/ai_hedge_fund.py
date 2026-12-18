# /// script
# requires-python = ">=3.13"
# dependencies = ["marimo==0.26.1", "pytrade"]
#
# [tool.uv.sources]
# pytrade = { path = "../../../..", editable = true }
# ///
import marimo

__generated_with = "0.26.1"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Verdicts
    """)


@app.cell(hide_code=True)
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _():
    print('⚖️')


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    (ai-hedge-fund-verdict)=
      ## AI Hedge Fund
      *version xxxx*

    - test1
    - test2
    """)


if __name__ == "__main__":
    app.run()
