"""Ferramenta local opcional da Perfeito. Requer apenas Python 3.9+."""

import argparse
import filecmp
from pathlib import Path
import re
import shutil
import sys
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "skills" / "perfeito"
DESTINOS = {"codex": ".agents", "claude": ".claude"}
ARQUIVOS = (
    "SKILL.md", "agents/openai.yaml",
    *(f"references/{tema}.md" for tema in (
        "avaliacao", "codigo", "decisoes", "documentos", "ensino", "fabricacao", "revisao"
    )),
)


def verificar(pasta):
    """Verifica a distribuição antes de copiar ou empacotar."""
    if pasta.is_symlink() or not pasta.is_dir():
        raise ValueError("A pasta da skill não foi encontrada ou é um link simbólico.")
    arquivos = set()
    for p in pasta.rglob("*"):
        if p.is_symlink():
            raise ValueError(f"Link simbólico recusado: {p.name}")
        if p.is_file():
            arquivos.add(p.relative_to(pasta).as_posix())
            if not p.read_text(encoding="utf-8").strip():
                raise ValueError(f"Arquivo vazio: {p.name}")
    if set(ARQUIVOS) != arquivos:
        raise ValueError(f"Arquivos ausentes ou inesperados: {sorted(set(ARQUIVOS) ^ arquivos)}")
    skill = (pasta / "SKILL.md").read_text(encoding="utf-8")
    if not skill.startswith("---\nname: perfeito\ndescription: >-\n"):
        raise ValueError("O cabeçalho da Perfeito foi alterado.")
    partes = skill.split("\n---\n", 1)
    if len(partes) != 2 or not partes[0].split("description: >-")[1].strip():
        raise ValueError("Cabeçalho incompleto.")
    links = set(re.findall(r"\]\((references/[^)]+)\)", partes[1]))
    if links != {p for p in ARQUIVOS if p.startswith("references/")}:
        raise ValueError("Referências do núcleo não correspondem aos sete guias.")
    if "$perfeito" not in (pasta / "agents/openai.yaml").read_text(encoding="utf-8"):
        raise ValueError("A chamada do Codex não foi encontrada.")


def instalar(app, home=None):
    """Instala sem sobrescrever versões antigas, alterações locais ou links."""
    verificar(SOURCE)
    destino = (home or Path.home()) / DESTINOS[app] / "skills" / "perfeito"
    if destino.is_symlink():
        raise ValueError(f"Destino é um link simbólico: {destino}")
    if destino.exists():
        try:
            verificar(destino)
            igual = all(filecmp.cmp(SOURCE / p, destino / p, shallow=False) for p in ARQUIVOS)
        except (OSError, ValueError):
            igual = False
        if igual:
            print(f"Cópia idêntica já instalada em {destino}")
            return
        raise ValueError(f"Destino diferente. Preserve a cópia atual fora da pasta de skills antes de atualizar: {destino}")
    destino.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destino.parent) as tmp:
        staged = Path(tmp) / "perfeito"
        shutil.copytree(SOURCE, staged)
        verificar(staged)
        if destino.exists() or destino.is_symlink():
            raise ValueError("O destino mudou. Nenhum arquivo foi substituído.")
        staged.rename(destino)
    print(f"Arquivos instalados em {destino}")


def empacotar(destino):
    """Produz um ZIP com uma pasta e somente os arquivos da skill."""
    verificar(SOURCE)
    destino.parent.mkdir(parents=True, exist_ok=True)
    if destino.exists() or destino.is_symlink():
        raise ValueError(f"Arquivo já existente: {destino}. Escolha outro caminho.")
    with ZipFile(destino, "x") as pacote:
        for p in sorted(ARQUIVOS):
            info = ZipInfo(f"perfeito/{p}", date_time=(2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            pacote.writestr(info, (SOURCE / p).read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(destino) as pacote:
        if pacote.testzip() is not None or any(
            pacote.read(f"perfeito/{p}") != (SOURCE / p).read_bytes() for p in ARQUIVOS
        ):
            raise ValueError("Falha ao verificar o pacote.")
    print(f"Pacote verificado em {destino}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="acao", required=True)
    sub.add_parser("verificar")
    ins = sub.add_parser("instalar")
    ins.add_argument("app", choices=DESTINOS)
    zipar = sub.add_parser("empacotar")
    zipar.add_argument("--saida", type=Path, default=ROOT / "dist" / "perfeito.zip")
    args = parser.parse_args()
    if args.acao == "verificar":
        verificar(SOURCE)
        print("Estrutura válida. Núcleo, metadados e sete guias presentes.")
    elif args.acao == "instalar":
        instalar(args.app)
    else:
        empacotar(args.saida)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as erro:
        sys.exit(str(erro))
