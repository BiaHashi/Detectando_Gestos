# Importa o OpenCV, que permite usar a câmera e trabalhar com imagens.
import cv2

# Importa o MediaPipe, que permite detectar e rastrear pontos das mãos.
# "mp" é um apelido para escrever menos.
import mediapipe as mp


# Liga a câmera de número 0 (normalmente a webcam principal).
# VideoCapture significa "captura de vídeo".
cap = cv2.VideoCapture(0)


# Acessa a ferramenta do MediaPipe responsável pela detecção de mãos.
mp_hands = mp.solutions.hands

# Acessa a ferramenta responsável por desenhar pontos e linhas nas mãos.
# drawing_utils significa "utilitários de desenho".
mp_drawing = mp.solutions.drawing_utils


# Configura o detector de mãos.
hands = mp_hands.Hands(

    # False = considera que as imagens fazem parte de um vídeo.
    # True = considera cada imagem como uma fotografia independente.
    static_image_mode=False,

    # Define a quantidade máxima de mãos que podem ser detectadas.
    max_num_hands=2,

    # Exige confiança mínima de 80% para detectar uma mão.
    min_detection_confidence=0.8,

    # Exige confiança mínima de 50% para continuar rastreando a mão.
    min_tracking_confidence=0.5
)


# Cria uma lista com os IDs dos pontos das pontas dos cinco dedos.
# Tip significa "ponta".
# ID 4 = polegar.
# ID 8 = indicador.
# ID 12 = dedo médio.
# ID 16 = anelar.
# ID 20 = mindinho.
tip_ids = [4, 8, 12, 16, 20]


# Cria uma função para contar os dedos levantados.
# count_fingers significa "contar dedos".
# image = imagem capturada pela câmera.
# hand_landmarks = pontos das mãos encontradas.
# hand_no = índice da mão que será analisada.
# O valor padrão 0 indica a primeira mão detectada.
def count_fingers(image, hand_landmarks, hand_no=0):

    # Verifica se pelo menos uma mão foi encontrada.
    if hand_landmarks:

        # Pega os 21 pontos da mão escolhida.
        # Cada ponto possui três coordenadas: x, y e z.
        # x = posição horizontal.
        # y = posição vertical.
        # z = profundidade relativa.
        landmarks = hand_landmarks[hand_no].landmark

        # Mostraria os pontos da mão no terminal (está desativado).
        # print(landmarks)

        # Cria uma lista vazia para guardar o estado dos dedos.
        # 1 = dedo aberto.
        # 0 = dedo fechado.
        fingers = []


        # Percorre os IDs das pontas dos cinco dedos.
        # lm_index recebe um ID diferente a cada repetição.
        for lm_index in tip_ids:

            # Pega a coordenada vertical da ponta do dedo.
            # finger_tip_y significa "posição vertical da ponta do dedo".
            finger_tip_y = landmarks[lm_index].y

            # Pega a coordenada vertical de uma articulação do dedo.
            # lm_index-2 localiza um ponto anterior à ponta do dedo.
            finger_bottom_y = landmarks[lm_index-2].y

            # Pega a coordenada horizontal da ponta do dedo.
            # Essa coordenada será utilizada na análise do polegar.
            thumb_tip_x = landmarks[lm_index].x

            # Pega a coordenada horizontal de uma articulação do dedo.
            thumb_bottom_x = landmarks[lm_index-2].x


            # Verifica se o dedo analisado NÃO é o polegar.
            # != significa "diferente de".
            # O ID 4 representa a ponta do polegar.
            if lm_index != 4:

                # Verifica se a ponta do dedo está acima da articulação.
                # Nas imagens, o eixo Y aumenta de cima para baixo.
                # Portanto, um valor menor de Y indica uma posição mais alta.
                if finger_tip_y < finger_bottom_y:

                    # Adiciona o número 1 à lista, indicando dedo aberto.
                    # append() significa "acrescentar".
                    fingers.append(1)

                    # Mostra no terminal qual dedo está aberto.
                    print("Dedo com ID ", lm_index, " está aberto.")


                # Verifica se a ponta do dedo está abaixo da articulação.
                # Nesse caso, considera o dedo fechado.
                if finger_tip_y > finger_bottom_y:

                    # Adiciona o número 0 à lista, indicando dedo fechado.
                    fingers.append(0)

                    # Mostra no terminal qual dedo está fechado.
                    print("Dedo com ID ", lm_index, " está fechado.")


            # Executa este bloco quando o dedo analisado é o polegar.
            # O polegar será analisado utilizando o eixo X,
            # em vez do eixo Y.
            else:

                # Verifica se a ponta do polegar está mais à direita
                # do que a articulação utilizada como referência.
                # Nesse caso, considera o polegar aberto.
                if thumb_tip_x > thumb_bottom_x:

                    # Adiciona 1 à lista, indicando polegar aberto.
                    fingers.append(1)

                    # Mostra a informação no terminal.
                    print("Polegar está aberto.")


                # Verifica se a ponta do polegar está mais à esquerda
                # do que a articulação utilizada como referência.
                # Nesse caso, considera o polegar fechado.
                if thumb_tip_x < thumb_bottom_x:

                    # Adiciona 0 à lista, indicando polegar fechado.
                    fingers.append(0)

                    # Mostra a informação no terminal.
                    print("Polegar está fechado.")


        # Conta quantas vezes o número 1 aparece na lista fingers.
        # count() significa "contar".
        # O resultado representa a quantidade de dedos levantados.
        total_fingers = fingers.count(1)


        # Cria um texto contendo a quantidade de dedos levantados.
        # O f antes das aspas permite inserir variáveis dentro do texto.
        # Essa estrutura é conhecida como f-string.
        text = f"Dedos: {total_fingers}"


        # Escreve o texto sobre a imagem capturada pela câmera.
        # putText significa "colocar texto".
        cv2.putText(

            # Imagem na qual o texto será escrito.
            image,

            # Texto que será exibido.
            text,

            # Coordenadas iniciais do texto (X, Y).
            (50, 50),

            # Define o estilo da fonte.
            cv2.FONT_HERSHEY_SIMPLEX,

            # Define a escala do tamanho da fonte.
            1,

            # Define a cor azul no formato BGR.
            (255, 0, 0),

            # Define a espessura das letras em pixels.
            2
        )


# Cria uma função para desenhar os pontos e as conexões das mãos.
# draw_hand_landmarks significa "desenhar pontos de referência da mão".
# image = imagem na qual os pontos serão desenhados.
# hand_landmarks = pontos das mãos detectadas.
def draw_hand_landmarks(image, hand_landmarks):

    # Verifica se alguma mão foi encontrada.
    if hand_landmarks:

        # Percorre todas as mãos detectadas pelo MediaPipe.
        # landmarks recebe os pontos de uma mão a cada repetição.
        for landmarks in hand_landmarks:

            # Desenha os 21 pontos da mão e suas conexões.
            mp_drawing.draw_landmarks(

                # Imagem na qual os pontos serão desenhados.
                image,

                # Pontos da mão que será desenhada.
                landmarks,

                # Define quais pontos deverão ser conectados.
                mp_hands.HAND_CONNECTIONS
            )


# Repete o programa continuamente até mandarmos parar.
while True:

    # Captura uma imagem da câmera.
    # success = indica se a captura funcionou (True ou False).
    # image = armazena a imagem capturada.
    success, image = cap.read()


    # Verifica se houve uma falha na captura da imagem.
    # not inverte o valor booleano de success.
    if not success:

        # Mostra uma mensagem de erro no terminal.
        print("Não foi possível capturar a imagem na câmera.")

        # Encerra o laço de repetição.
        break


    # Espelha horizontalmente a imagem capturada.
    # flip significa "inverter".
    # 1 = inversão horizontal.
    # 0 = inversão vertical.
    # -1 = inversão horizontal e vertical.
    image = cv2.flip(image, 1)


    # Converte a imagem do formato BGR para RGB.
    # O OpenCV utiliza BGR por padrão.
    # O MediaPipe espera receber a imagem no formato RGB.
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)


    # Envia a imagem para o MediaPipe detectar e rastrear mãos.
    # process() significa "processar".
    # results armazena os resultados obtidos durante a análise.
    results = hands.process(image_rgb)


    # Obtém os pontos de referência das mãos encontradas.
    # multi_hand_landmarks pode armazenar os pontos de várias mãos.
    # Caso nenhuma mão seja encontrada, normalmente retorna None.
    hand_landmarks = results.multi_hand_landmarks


    # Chama a função responsável por desenhar os pontos
    # e as conexões das mãos sobre a imagem original.
    draw_hand_landmarks(image, hand_landmarks)


    # Chama a função responsável por contar os dedos levantados.
    # Como hand_no não foi informado, utiliza o valor padrão 0.
    # Portanto, analisa somente a primeira mão detectada.
    count_fingers(image, hand_landmarks)


    # Exibe a imagem em uma janela chamada "Controlador de Midia".
    cv2.imshow("Controlador de Midia", image)


    # Aguarda aproximadamente 1 milissegundo e verifica
    # se alguma tecla foi pressionada.
    # Guarda o código da tecla na variável key.
    key = cv2.waitKey(1)


    # Verifica se a tecla Espaço foi pressionada.
    # 32 = código correspondente à tecla Espaço.
    if key == 32:

        # Encerra o laço de repetição.
        break


# Encerra o detector de mãos do MediaPipe.
# close() significa "fechar".
hands.close()

# Desliga e libera a câmera.
# release() significa "liberar".
cap.release()

# Fecha todas as janelas abertas pelo OpenCV.
cv2.destroyAllWindows()