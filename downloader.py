import io
import sys
import urllib.request as request
import zipfile
import os

BUFF_SIZE = 1024

def download(response, output):
    total_downloaded = 0
    while True:
        data = response.read(BUFF_SIZE)
        if not data:
            break
        total_downloaded += len(data)
        output.write(data)
        print(f"Downloaded {total_downloaded}")

def unzip_file(path):
    if not os.path.exists(path):
        print(f"Arquivo {path} não existe")
        return
    
    with zipfile.ZipFile(path, 'r') as z:
        z.extractall()
        print("Arquivos extraídos.")

def main():
    if len(sys.argv) < 2:
        print("Uso: python script.py <URL>")
        return

    url = sys.argv[1]

    print("Baixando...")
    response = request.urlopen(url)
    out_file = io.FileIO("saida.zip", mode="wb")

    download(response, out_file)

    out_file.close()
    response.close()

    print("Download concluído.")
op = input("Deseja descompactar o arquivo? (S/N): ").strip().upper()

if op == "S":
    unzip_file("saida.zip")
    print("Arquivos extraídos.")
else:
    print("Arquivo NÃO foi descompactado.")
    
    print("Descompactando...")

    unzip_file("saida.zip")

    print("Processo finalizado.")

if __name__ == "__main__":
    main()
