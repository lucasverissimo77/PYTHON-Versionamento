#Baixador de Videos - Youtube, TikTok e Instagram
#En - Video Downloader for YouTube, TikTok and Instagram
#Feito por Lucas Verissimo
#Versão 1.1

import yt_dlp

def baixar_video(url):
    # Configuracoes do yt-dlp
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',  # baixa a melhor qualidade disponível
        'outtmpl': '%(title)s.%(ext)s',        # nome do arquivo baseado no título do vídeo
        'noplaylist': True,                    # baixa apenas o vídeo, não a playlist inteira
        'quiet': False,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print("\nBaixando, aguarde...\n")
            ydl.download([url])
        print("\nParabéns! Você conseguiu fazer o download do seu vídeo.")
        print(f"Link: {url}\n")
    except Exception as e:
        print(f"\nOcorreu um erro ao baixar o vídeo: {e}")
        print("Verifique se o link está correto e se você tem o FFmpeg instalado.\n")

if __name__ == "__main__":
    print("=== Baixador de Vídeos (YouTube, TikTok, Instagram) ===\n")
    link = input("Cole o Link/URL do vídeo aqui! \n>  ").strip()

    if not link:
        print("Nenhum link foi informado.")
    else:
        baixar_video(link)
