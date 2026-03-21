####BLOCO-1####
####CapturandoMicrofone-SalvandoArquivo####
####INICIO####
import pyaudio
import wave


#Configura parâmetros
chunk = 1024
format = pyaudio.paInt16
channels = 1
rate = 44100
seconds = 5
filename = "request_audio.wav"

p = pyaudio.PyAudio()


#Abre microfone
stream = p.open(format=format,
                channels=channels,
                rate=rate,
                input=True,
                frames_per_buffer=chunk)

print("Gravando...")
frames = []

#Lê áudio em pedaços e Armazena em memória
for _ in range(0, int(rate / chunk * seconds)):
    data = stream.read(chunk)
    frames.append(data)

stream.stop_stream()
stream.close()
p.terminate()

#Junta tudo e Salva como
with wave.open(filename, 'wb') as wf:
    wf.setnchannels(channels)
    wf.setsampwidth(p.get_sample_size(format))
    wf.setframerate(rate)
    wf.writeframes(b''.join(frames))

print("Gravação finalizada")

#Mostra onde o arquivo está salvo para ser aberto e visualizado
import os
print(os.path.abspath(filename))

####BLOCO-1####
####CapturandoMicrofone-SalvandoArquivo####
####FIM####

####BLOCO-2####
####Converte audio em texto####
####INICIO####

import whisper

model = whisper.load_model("base")

result = model.transcribe(os.path.abspath(filename), language="pt")

transcription = result["text"]
print(transcription)

####BLOCO-2####
####Converte audio em texto####
####FIM####

####BLOCO-3####
####Conecta com o chatGPT####
####INICIO####

from openai import OpenAI

# Configura a chave de API da OpenAI usando a variável de ambiente 'OPENAI_API_KEY'
client = OpenAI(api_key=("CHAVE-API"))


# Envia uma requisição à API do ChatCompletion - IMPORTANTE -> É preciso ter creditos em seu login no chat GPT ara que a integração funcione
# Lembrando que, a variável 'transcription' contém a transcrição do nosso áudio.

response = client.responses.create(
    model="gpt-4.1-mini",
    input=transcription
)

# Obtém a resposta gerada pelo ChatGPT
texto_escrito = response.output_text

#Trecho Utilizado para testar o parametro passado depois para o gTTS
#texto_escrito = "Olá, isso é um teste." 


print(texto_escrito)

####BLOCO-3####
####Conecta com o chatGPT####
####FIM####


####BLOCO-4####
####Sintetizando a Voz com o google para o texto de resposta do GPT####
####INICIO####

from gtts import gTTS

gtts_object = gTTS(text=texto_escrito, lang='pt-br')

gtts_object.save("response_audio.mp3")

import os

os.system("response_audio.mp3")

####BLOCO-4####
####Sintetizando a Voz com o google para o texto de resposta do GPT####
####FIM####