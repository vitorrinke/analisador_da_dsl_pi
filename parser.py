import re
import os
import time

def load_dsl_file(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
            return content.replace('\ufeff', '').replace('\r','')
    except FileNotFoundError:
        return ""

def check_syntax(dsl: str) -> bool:
    blocks = re.split(r'\bbau_id\b', dsl)
    for block in blocks:
        block = block.strip()
        if not block:
            continue
        match_id = re.search(r'"([^"]+)"', block)
        if not match_id:
            return False
        match_block = re.search(r'\{(.*)\}', block, re.DOTALL)
        if not match_block:
            return False
        block_text = match_block.group(1)
        match_random = re.search(r'random\s*\(\s*\{\s*([0-9,\s]+?)\s*\}\s*\)', block_text, re.DOTALL)
        if not match_random:
            return False
    return True

def check_all_dsls(folder="DSLs"):
    if not os.path.exists(folder):
        print(f"Pasta '{folder}' não encontrada!")
        return
    files = [f for f in os.listdir(folder) if f.endswith(".txt")]
    if not files:
        print("Nenhum arquivo DSL (.txt) encontrado na pasta.")
        return
    for file_name in files:
        path = os.path.join(folder, file_name)
        dsl = load_dsl_file(path)
        print(f"Verificando {file_name}...")
        if not dsl:
            print("  Erro: arquivo vazio ou não encontrado.")
        elif check_syntax(dsl):
            print("  Script válido!\n")
        else:
            print("  Erro de sintaxe!\n")

if __name__ == "__main__":
    
    try:
        while True:
            check_all_dsls("DSLs")
            time.sleep(10000)  
    except KeyboardInterrupt:
        print("")
