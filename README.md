TUTORIAL: CRIAR E CENTRALIZAR A BIBLIOTECA E COMANDO CLI (gerar_exe_dgp)
===============================================================================
## 📋 Sumário
1. [ESTRUTURA DA PASTA DO PROJETO LOCAL](#1-ESTRUTURA-DA-PASTA-DO-PROJETO-LOCAL)
2. [PUBLICAR NO GITHUB](#2-PUBLICAR-NO-GITHUB)
3. [INSTALAR E ATUALIZAÇÕES](#3-INSTALAR-E-ATUALIZAÇÕES)
4. [COMO USAR NOS SEUS PROJETOS](#4-COMO-USAR-NOS-SEUS-PROJETOS)
5. [EXEMPLOS DE CÓDIGO DE COMO UTILIZAR](#5-EXEMPLOS-DE-CÓDIGO-DE-COMO-UTILIZAR)

---------------------------------------------------------
## 1. ESTRUTURA DA PASTA DO PROJETO LOCAL
---------------------------------------------------------
Crie uma pasta com o nome gerar_exe_dgp e coloque os dois arquivos dentro dela:
```
gerar_exe_dgp/
    ├── gerar_exe_dgp.py
    ├── pyproject.toml
    ├── README.md
    ├── LICENSE (Opcional)
    ├── .gitignore
    ├── .editorconfig
    ├── requirements-dev.txt
    └── CHANGELOG.md
```
---------------------------------------------------------
## 2. PUBLICAR NO GITHUB
---------------------------------------------------------
Repositório público ou privado no GitHub com o nome gerar_exe_dgp.

URL do repositório: https://github.com/davigopi/gerar_exe_dgp

---------------------------------------------------------
## 3. INSTALAR E ATUALIZAÇÕES
---------------------------------------------------------

Abra o terminal do seu computador, ative o ambiente virtual e, no diretório do repositório gerar_exe_dgp, execute

### A) INSTALAR A FERRAMENTA NO COMPUTADOR
```bash
pip install git+https://github.com/davigopi/gerar_exe_dgp.git
```

### B) ATUALIZAR A FERRAMENTA NO FUTURO

Alterado a version em pyproject.toml:
```bash
pip install --upgrade git+https://github.com/davigopi/gerar_exe_dgp.git
```
Força a atualização:
```bash
pip install --force-reinstall git+https://github.com/davigopi/gerar_exe_dgp.git
```
```bash
pip install --upgrade --no-cache-dir git+https://github.com/davigopi/gerar_exe_dgp.git
```

### C) INSTALAR REQUIREMENTS

```bash
pip install -r venv\Lib\site-packages\gerar_exe_dgp\requirements.txt
```
---------------------------------------------------------
## 4. COMO USAR NOS SEUS PROJETOS
---------------------------------------------------------
- Via importação dentro de scripts Python futuros:
```python
from gerar_exe_dgp import gerar_exe_dgp
```
```python
import gerar_exe_dgp
```
- Via terminal (em qualquer pasta de projeto React Native, Python, etc., após instalar com `pip install`):
  Basta abrir o terminal na pasta desejada e digitar:
```bash
gerar-exe-dgp
```
Ou via módulo Python:
```bash
python -m gerar_exe_dgp
```
- Sem instalar (executando diretamente o script por caminho absoluto ou relativo):
```bash
python C:\administrador\script_automacao\gerar_exe_dgp\gerar_exe_dgp.py
```
Ou usando caminho relativo (se estiver na pasta irmã):
```bash
python ..\gerar_exe_dgp\gerar_exe_dgp.py
```

---------------------------------------------------------
## CÓDIGO gerar_exe_dgp
---------------------------------------------------------
Ferramenta automatizada em Python para empacotar scripts e projetos em arquivos executáveis (.exe) standalone utilizando PyInstaller.

### Problema de Negócio
Facilitar a distribuição e execução de scripts de automação Python como executáveis portáteis (.exe) sem necessidade de instalação prévia de interpretador ou dependências pelo usuário final.

### Tecnologias Utilizadas
- **Linguagem:** Python
- **Frameworks/Libs:** PyInstaller, PySide6, Pathlib, Subprocess
- **Ambiente:** Windows / CLI

### Funcionalidades Principais
- [x] Detecção automática de scripts principais e arquivos .py
- [x] Verificação e instalação automática de requirements.txt e dependências essenciais
- [x] Compilação automatizada com PyInstaller (--onefile, --noconsole, suporte a ícones .ico)
- [x] Organização da pasta dist/build e disponibilização do .exe na raiz do projeto


---------------------------------------------------------
## 5. EXEMPLOS DE CÓDIGO DE COMO UTILIZAR
---------------------------------------------------------

### A) Exemplo Básico (Inicialização e Verificação Simples)
```python
import gerar_exe_dgp

# A biblioteca empacota o projeto atual para executável (.exe)
```

### B) Exemplo Avançado (Tratamento de Modais, Loading e Exceções)
```python
from gerar_exe_dgp import main

if __name__ == "__main__":
    # Dispara o assistente interativo de compilação
    main()
```

### C) Exemplo de Execução CLI / Teste Integrado
```bash
# Executar comando CLI instalado
gerar-exe-dgp

# Ou via módulo Python
python -m gerar_exe_dgp

# Instalar ou atualizar diretamente do GitHub
pip install --upgrade git+https://github.com/davigopi/gerar_exe_dgp.git
```
