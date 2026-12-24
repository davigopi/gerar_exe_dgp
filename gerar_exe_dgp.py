# -*- coding: utf-8 -*-
"""
==============================================================================
  GERADOR AUTOMATICO DE EXECUTAVEL (.EXE) - GERAR_EXE_PY_DGP.PY
  Suporta projetos Python (PyInstaller) e JavaScript/Node.js (pkg)
==============================================================================
"""

import os
import sys
import subprocess
import glob
import shutil
from pathlib import Path

def main():
    current_dir = Path.cwd()
    prog_name = current_dir.name

    has_python = list(current_dir.glob("*.py"))
    has_node = (current_dir / "package.json").exists() or list(current_dir.glob("*.js"))
    has_gui_or_spec = (current_dir / "gui.py").exists() or bool(list(current_dir.glob("*.spec")))

    print("==========================================")
    print(f"   GERADOR AUTOMATICO DE EXECUTAVEL")
    print(f"   Projeto: {prog_name}")
    print("==========================================")

    mode = "python"
    if has_python and has_node:
        print(" [1] Python (PyInstaller)")
        print(" [2] JavaScript / Node.js (pkg)")
        if has_gui_or_spec:
            print(" [INFO] Detectado 'gui.py' ou arquivo .spec. Aplicacao Python identificada (com backend Node em segundo plano).")
            escolha = input("Escolha o tipo de projeto para gerar o .exe [1/2] (Padrao: 1 [Python]): ").strip()
            if escolha == "2":
                mode = "node"
            else:
                mode = "python"
        else:
            escolha = input("Escolha o tipo de projeto para gerar o .exe [1/2] (Padrao: 1): ").strip()
            if escolha == "2":
                mode = "node"
    elif has_node and not has_python:
        mode = "node"
    else:
        mode = "python"

    if mode == "node":
        main_script = "index.js"
        js_files = list(current_dir.glob("*.js"))
        if js_files:
            if (current_dir / "index.js").exists():
                main_script = "index.js"
            else:
                main_script = js_files[0].name

        print(f"  Tipo: JavaScript / Node.js")
        print(f"  Script principal: {main_script}")
        print(f"  Executavel: {prog_name}.exe")
        print("==========================================")

        resp = input("Deseja continuar? [S / n / X (Sair)]: ").strip().lower()
        if resp == 'x':
            print("Operacao cancelada.")
            sys.exit(0)
        elif resp == 'n':
            new_script = input("Digite o nome do script .js principal: ").strip()
            if new_script:
                main_script = new_script

        print("\n[1/3] Verificando Node.js, npm e ferramentas...")
        try:
            subprocess.run(["node", "--version"], check=True, capture_output=True)
            subprocess.run(["npm", "--version"], check=True, capture_output=True)
        except Exception:
            print("[ERRO] Node.js ou npm nao encontrados!")
            input("Pressione Enter para sair...")
            sys.exit(1)

        print("[2/3] Instalando dependencias do Node (npm install e pkg)...")
        pkg_check = subprocess.run(["npx", "pkg", "--version"], capture_output=True)
        if pkg_check.returncode != 0:
            print("Instalando 'pkg' globalmente...")
            subprocess.run(["npm", "install", "-g", "pkg"], capture_output=True)

        if (current_dir / "package.json").exists():
            subprocess.run(["npm", "install"], capture_output=True)

        print("[3/3] Compilando executavel Node.js com pkg...")
        cmd = ["npx", "pkg", main_script, "--target", "node20-win-x64", "--output", f"{prog_name}.exe"]
        res = subprocess.run(cmd)

        if res.returncode != 0:
            cmd = ["npx", "pkg", main_script, "--output", f"{prog_name}.exe"]
            res = subprocess.run(cmd)

        if res.returncode != 0:
            print("[ERRO] Falha ao compilar com pkg!")
            input("Pressione Enter para sair...")
            sys.exit(1)

        print()
        print("==========================================")
        print(f" SUCESSO! Executavel gerado: {prog_name}.exe")
        print("==========================================")

    else:
        main_script = ""
        if (current_dir / "gui.py").exists():
            main_script = "gui.py"
        else:
            all_dgp_files = list(current_dir.glob("*_dgp.py")) + list(current_dir.glob("**/*_dgp.py"))
            dgp_files = [f for f in all_dgp_files if f.resolve() != Path(__file__).resolve()]
            if dgp_files:
                main_script = str(dgp_files[0].relative_to(current_dir))
            else:
                py_files = [f for f in current_dir.glob("*.py") if f.resolve() != Path(__file__).resolve()]
                if py_files:
                    main_script = py_files[0].name
                else:
                    main_script = "main.py"

        print(f"  Tipo: Python (PyInstaller)")
        print(f"  Script principal: {main_script}")
        print(f"  Executavel: {prog_name}.exe")
        print("==========================================")

        resp = input("Deseja continuar? [S / n / X (Sair)]: ").strip().lower()
        if resp == 'x':
            print("Operacao cancelada.")
            sys.exit(0)
        elif resp == 'n':
            new_script = input("Digite o novo nome do script principal: ").strip()
            if new_script:
                main_script = new_script

        print("\n[1/4] Verificando Python e ferramentas...")
        try:
            subprocess.run(["python", "--version"], check=True, capture_output=True)
        except Exception:
            print("[ERRO] Python nao encontrado!")
            input("Pressione Enter para sair...")
            sys.exit(1)

        subprocess.run(["python", "-m", "pip", "install", "--upgrade", "pip"], capture_output=True)
        subprocess.run(["python", "-m", "pip", "install", "pyinstaller", "PySide6"], capture_output=True)

        print("[2/4] Verificando dependencias (requirements.txt)...")
        req_file = current_dir / "requirements.txt"
        if req_file.exists():
            print("Instalando dependencias...")
            subprocess.run(["python", "-m", "pip", "install", "-r", "requirements.txt"], capture_output=True)

        print("[3/4] Compilando executavel...")
        spec_file = current_dir / f"{prog_name}.spec"
        if spec_file.exists():
            cmd = ["python", "-m", "PyInstaller", "--clean", f"{prog_name}.spec"]
        else:
            icon_files = list(current_dir.glob("*.ico"))
            icon_param = f"--icon={icon_files[0].name}" if icon_files else ""
            cmd = ["python", "-m", "PyInstaller", "--name", prog_name, "--onefile", "--noconsole", "--clean"]
            if icon_param:
                cmd.append(icon_param)
            cmd.append(main_script)

        res = subprocess.run(cmd)
        if res.returncode != 0:
            print("[ERRO] Falha ao compilar com PyInstaller!")
            input("Pressione Enter para sair...")
            sys.exit(1)

        print("[4/4] Copiando e limpando arquivos temporarios...")
        dist_exe = current_dir / "dist" / f"{prog_name}.exe"
        target_exe = current_dir / f"{prog_name}.exe"

        if dist_exe.exists():
            if target_exe.exists():
                try:
                    target_exe.unlink()
                except Exception:
                    pass
            
            try:
                shutil.copy(str(dist_exe), str(target_exe))
            except PermissionError:
                print(f"\n[ERRO] Permissao negada ao substituir '{prog_name}.exe'.")
                print(f"O arquivo '{prog_name}.exe' esta em execucao ou aberto no momento.")
                print("Feche a aplicacao e execute novamente.")
                input("Pressione Enter para sair...")
                sys.exit(1)

            for folder in ["build", "dist"]:
                folder_path = current_dir / folder
                if folder_path.exists():
                    shutil.rmtree(folder_path, ignore_errors=True)

            print()
            print("==========================================")
            print(f" SUCESSO! Executavel gerado: {prog_name}.exe")
            print("==========================================")
        else:
            print()
            print("[ERRO] O executavel nao foi encontrado em dist\\")

    input("Pressione Enter para continuar...")

if __name__ == "__main__":
    main()
