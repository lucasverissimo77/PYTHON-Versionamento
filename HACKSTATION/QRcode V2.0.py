#Sistema de Gerar Qr Code
#Feito por Lucas Verissimo
#Versão 2.0

import qrcode
from qrcode.image.svg import SvgPathFillImage
from PIL import Image
import os


def gerar_qrcode(conteudo, formato, nome_arquivo):
    """Gera o QR Code e salva no formato escolhido."""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(conteudo)
    qr.make(fit=True)

    # Monta o caminho completo do arquivo
    caminho = os.path.join(os.getcwd(), nome_arquivo)

    try:
        if formato.lower() == "svg":
            img = qr.make_image(image_factory=SvgPathFillImage, fill_color="black", back_color="white")
            img.save(caminho)
        else:
            img = qr.make_image(fill_color="black", back_color="white")
            # Converte para RGB se for JPEG/JPG (evita problema com modo P ou RGBA)
            if formato.lower() in ("jpeg", "jpg"):
                img = img.convert("RGB")
            img.save(caminho, format=formato.upper())

        print(f"\nQR Code salvo com sucesso em: {caminho}")
        return True

    except Exception as e:
        print(f"\nErro ao salvar o QR Code: {e}")
        return False


def main():
    print("=" * 50)
    print("      GERADOR DE QR CODE - VERSÃO 2.0      ")
    print("=" * 50)
    print("Formatos disponíveis: PNG, JPEG, JPG, SVG\n")

    # 1. Pede o conteúdo (texto ou link)
    conteudo = input("Digite o texto ou o Link/URL: \n>  ").strip()
    if not conteudo:
        print("Você não digitou nenhum conteúdo. Encerrando...")
        return

    # 2. Pede o formato
    print("\nEscolha o formato do arquivo:")
    print("1 - PNG")
    print("2 - JPEG")
    print("3 - JPG")
    print("4 - SVG")

    opcao = input("\n>  ").strip()

    formatos = {
        "1": "png",
        "2": "jpeg",
        "3": "jpg",
        "4": "svg",
        "png": "png",
        "jpeg": "jpeg",
        "jpg": "jpg",
        "svg": "svg",
    }

    formato = formatos.get(opcao.lower())

    if not formato:
        print("Opção inválida. Encerrando...")
        return

    # 3. Pede o nome do arquivo (opcional)
    nome_arquivo = input("\nDigite o nome do arquivo (deixe em branco para usar 'qrcode'): \n>  ").strip()

    if not nome_arquivo:
        nome_arquivo = f"qrcode.{formato}"
    else:
        # Garante que a extensão corresponda ao formato escolhido
        if not nome_arquivo.lower().endswith(f".{formato}"):
            nome_arquivo = f"{nome_arquivo}.{formato}"

    # 4. Gera o QR Code
    print("\nGerando QR Code...")
    sucesso = gerar_qrcode(conteudo, formato, nome_arquivo)

    if sucesso:
        print("\nSeu QR Code está pronto e salvo permanentemente!")
        print("Você pode escanear esse arquivo a qualquer momento.")
    else:
        print("\nNão foi possível gerar o QR Code.")


if __name__ == "__main__":
    main()
