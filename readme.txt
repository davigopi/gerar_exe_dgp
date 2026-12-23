---------------------------------------------------------
## CÓDIGO gerar_exe_py_dgp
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

### A) Exemplo Básico (Importação e Execução Programática)
```python
import gerar_exe_py_dgp

# A biblioteca empacota o projeto atual para executável (.exe)
```

### B) Exemplo Avançado (Chamada da função principal em scripts personalizados)
```python
from gerar_exe_py_dgp import main

if __name__ == "__main__":
    # Dispara o assistente interativo de compilação
    main()
```

### C) Exemplo de Execução CLI / Teste Integrado
```bash
# Executar o pacote instalado via módulo Python
python -m gerar_exe_py_dgp

# Instalar ou atualizar diretamente do GitHub
pip install --upgrade git+https://github.com/davigopi/gerar_exe_py_dgp.git
```
