#!/usr/bin/env python3
"""
Security quick-check (non-invasive):
- checa arquivos sensíveis
- sugere permissões de arquivo
- não envia dados para lugar nenhum
"""
import os
import stat

SUSPICIOUS = ["wp-config.php", ".env", "config.php", "database.yml"]
found = []
for root, dirs, files in os.walk(".", topdown=True):
    # pular .git
    if ".git" in root.split(os.sep):
        continue
    for f in files:
        if f in SUSPICIOUS:
            found.append(os.path.join(root, f))

print("Quick security check:")
if found:
    print("Arquivos sensíveis encontrados:")
    for p in found:
        print(" -", p)
else:
    print("Nenhum arquivo sensível detectado pelo scanner rápido.")

# Sugestão de permissão (não aplica nada automaticamente)
print("\\nSugestões:")
print(" - Revise permissões de arquivos e pastas.")
print(" - Remova arquivos sensíveis do repositório e use variáveis de ambiente.")
