"""Geração do relatório: saída no terminal e arquivo Markdown."""

from pathlib import Path

import pandas as pd


def _md_cell(value) -> str:
    """Formata um valor de célula para uma tabela Markdown."""
    if isinstance(value, bool):
        return "sim" if value else "não"
    if isinstance(value, float):
        if pd.isna(value):
            return ""
        return f"{value:.4f}"
    if isinstance(value, (list, tuple, set)):
        return ", ".join(map(str, value))
    return str(value).replace("|", "\\|").replace("\n", " ")


def df_to_markdown(df: pd.DataFrame) -> str:
    """Converte um DataFrame em tabela Markdown sem depender de `tabulate`."""
    if df.empty:
        return "_Nenhum resultado._"
    cols = [str(c) for c in df.columns]
    lines = [
        "| " + " | ".join(cols) + " |",
        "| " + " | ".join("---" for _ in cols) + " |",
    ]
    for _, row in df.iterrows():
        lines.append("| " + " | ".join(_md_cell(v) for v in row.tolist()) + " |")
    return "\n".join(lines)


class Reporter:
    """Exibe os resultados no terminal e os acumula para o Markdown."""

    def __init__(self) -> None:
        self.parts = []

    def emit(self, text: str = "") -> None:
        print(text)
        self.parts.append(text)

    def section(self, title: str) -> None:
        print(f"\n{'=' * 78}\n{title}\n{'=' * 78}")
        self.parts.append(f"\n## {title}\n")

    def table(self, df: pd.DataFrame) -> None:
        md = df_to_markdown(df)
        print(md)
        self.parts.append(md + "\n")

    def save(self, path: Path) -> None:
        path.write_text("\n".join(self.parts) + "\n", encoding="utf-8")
