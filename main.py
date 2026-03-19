from pathlib import Path
from datetime import datetime
import shutil

# descompactar zip
shutil.unpack_archive("organizador.zip", "organizador")

pasta = Path("organizador")

total_arquivos = 0
extensoes_encontradas = []


for arquivo in pasta.glob("*.*"):  

    extensao = arquivo.suffix

    if extensao == "":
        extensao = "sem_extensao"
    else:
        extensao = extensao.replace(".", "")

    extensoes_encontradas.append(extensao)

    # cria pasta da extensão
    pasta_destino = pasta / extensao
    pasta_destino.mkdir(exist_ok=True)

    destino = pasta_destino / arquivo.name

    shutil.move(str(arquivo), destino)

    with open("registro.log", "a", encoding="utf-8") as log:
        data = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        log.write(f"{data}, {arquivo.name}, {destino}\n")

    total_arquivos += 1

print(f"Total de arquivos organizados: {total_arquivos}")
print("\nExtensões encontradas:", extensoes_encontradas)