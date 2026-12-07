from pathlib import Path

dossier = Path("/")

for chemin in sorted(dossier.rglob("*")):
  niveau = len(chemin.relative_to(dossier).parts) - 1
  indentation = "  " * niveau
  type_item = "📁" if chemin.is_dir() else "📄"
  print(f"{indentation}{type_item} {chemin.name}")