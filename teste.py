# Importa o MediaPipe, que permite detectar e rastrear
# pontos de referência de mãos, rostos e corpos.
# "mp" é um apelido para escrever menos.
import mediapipe as mp


# Mostra no terminal a versão instalada do MediaPipe.
# __version__ é um atributo que armazena a versão da biblioteca.
print("Versão:", mp.__version__)


# Acessa a ferramenta do MediaPipe responsável pela detecção de mãos.
# solutions significa "soluções".
# hands significa "mãos".
mp_hands = mp.solutions.hands


# Cria e configura o detector de mãos do MediaPipe.
hands = mp_hands.Hands(

    # Exige confiança mínima de 80% para detectar uma mão.
    min_detection_confidence=0.8,

    # Exige confiança mínima de 50% para acompanhar
    # a mão detectada ao longo dos frames.
    min_tracking_confidence=0.5
)


# Mostra uma mensagem informando que o detector
# de mãos do MediaPipe foi inicializado corretamente.
print("MediaPipe inicializado com sucesso!")


# Encerra o detector de mãos do MediaPipe.
# close() significa "fechar".
# Libera os recursos utilizados pelo detector.
hands.close()