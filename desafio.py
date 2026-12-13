# Importa o OpenCV, que permite usar a câmera e trabalhar com imagens.
import cv2

# Importa o MediaPipe, que permite detectar e rastrear os pontos das mãos.
# "mp" é um apelido para escrever menos.
import mediapipe as mp


# Liga a câmera de número 0 (normalmente a webcam principal).
cap = cv2.VideoCapture(0)


# Acessa a ferramenta do MediaPipe responsável pela detecção de mãos.
mp_hands = mp.solutions.hands

# Acessa a ferramenta responsável por desenhar pontos e linhas nas mãos.
# drawing_utils significa "utilitários de desenho".
mp_drawing = mp.solutions.drawing_utils


# Configura o detector de mãos.
hands = mp_hands.Hands(

    # False = considera que as imagens fazem parte de um vídeo.
    static_image_mode=False,

    # Permite detectar até duas mãos simultaneamente.
    max_num_hands=2,

    # Exige confiança mínima de 80% para detectar uma mão.
    min_detection_confidence=0.8,

    # Exige confiança mínima de 50% para acompanhar a mão.
    min_tracking_confidence=0.5
)


# Guarda os IDs dos pontos das pontas dos cinco dedos.
# 4 = polegar, 8 = indicador, 12 = médio,
# 16 = anelar, 20 = mindinho.
tip_ids = [4,8,12,16,20]


# Cria uma função para contar os dedos levantados de cada mão.
# image = imagem capturada pela câmera.
# hand_landmarks = pontos das mãos encontradas.
# hand_no = índice da mão que será analisada.
# hand_label = classificação da mão (direita ou esquerda).
# "Right" significa direita e "Left" significa esquerda.
def count_fingers(image, hand_landmarks, hand_no=0, hand_label="Right"):

    # Verifica se pelo menos uma mão foi encontrada.
    if hand_landmarks:

        # Pega os 21 pontos de referência da mão escolhida.
        # Cada ponto possui as coordenadas x, y e z.
        landmarks = hand_landmarks[hand_no].landmark

        # Mostraria os pontos da mão no terminal (está desativado).
        #print(landmarks)


        # Cria uma lista vazia para guardar o estado dos dedos.
        # 1 = dedo aberto.
        # 0 = dedo fechado.
        fingers = []


        # Percorre os IDs das pontas dos cinco dedos.
        # lm_index recebe um ID diferente a cada repetição.
        for lm_index in tip_ids:

            # Pega a posição vertical da ponta do dedo.
            finger_tip_y = landmarks[lm_index].y

            # Pega a posição vertical de uma articulação do dedo.
            # lm_index-2 localiza o ponto utilizado para comparação.
            finger_bottom_y = landmarks[lm_index-2].y


            # Pega a posição horizontal da ponta do dedo.
            # Essa coordenada será utilizada na análise do polegar.
            thumb_tip_x = landmarks[lm_index].x

            # Pega a posição horizontal de uma articulação.
            thumb_bottom_x = landmarks[lm_index-2].x


            # Verifica se o dedo analisado NÃO é o polegar.
            # O ID 4 representa a ponta do polegar.
            if lm_index != 4:

                # Verifica se a ponta do dedo está acima da articulação.
                # Nas imagens, o eixo Y aumenta de cima para baixo.
                # Um valor menor de Y indica uma posição mais alta.
                if finger_tip_y < finger_bottom_y:

                    # Adiciona 1 à lista, indicando dedo aberto.
                    fingers.append(1)

                    # Mostra no terminal qual dedo está aberto.
                    print("Dedo com ID ",lm_index," está aberto.")


                # Verifica se a ponta do dedo está abaixo da articulação.
                if finger_tip_y > finger_bottom_y:

                    # Adiciona 0 à lista, indicando dedo fechado.
                    fingers.append(0)

                    # Mostra no terminal qual dedo está fechado.
                    print("Dedo com ID ",lm_index," está fechado.")


            # Executa este bloco quando o dedo analisado é o polegar.
            # O polegar será analisado utilizando o eixo X.
            else:

                # Verifica se a mão analisada é a mão direita.
                if hand_label == "Right":

                    # Se a ponta do polegar estiver mais à esquerda
                    # do que a articulação, considera o polegar aberto.
                    if thumb_tip_x < thumb_bottom_x:

                        # Adiciona 1 à lista.
                        fingers.append(1)

                        # Mostra a informação no terminal.
                        print("Polegar direito aberto.")


                    # Caso contrário, considera o polegar direito fechado.
                    else:

                        # Adiciona 0 à lista.
                        fingers.append(0)

                        # Mostra a informação no terminal.
                        print("Polegar direito fechado.")


                # Executa este bloco quando a mão não é classificada
                # como direita, considerando que seja a mão esquerda.
                else:

                    # Se a ponta do polegar estiver mais à direita
                    # do que a articulação, considera o polegar aberto.
                    if thumb_tip_x > thumb_bottom_x:

                        # Adiciona 1 à lista.
                        fingers.append(1)

                        # Mostra a informação no terminal.
                        print("Polegar esquerdo aberto.")


                    # Caso contrário, considera o polegar esquerdo fechado.
                    else:

                        # Adiciona 0 à lista.
                        fingers.append(0)

                        # Mostra a informação no terminal.
                        print("Polegar esquerdo fechado.")


        # Conta quantas vezes o número 1 aparece na lista fingers.
        # O resultado representa a quantidade de dedos levantados.
        total_fingers = fingers.count(1)


        # Cria um texto contendo a classificação da mão
        # e a quantidade de dedos levantados.
        # O f antes das aspas permite inserir variáveis dentro do texto.
        # Exemplo: "Right: 3" ou "Left: 5".
        text = f"{hand_label}: {total_fingers}"


        # Calcula a posição vertical em que o texto será escrito.
        # Isso evita que os textos das duas mãos fiquem sobrepostos.
        # hand_no = 0: posição Y será 50.
        # hand_no = 1: posição Y será 100.
        pos_y = 50 +(hand_no*50)


        # Escreve o texto sobre a imagem capturada pela câmera.
        cv2.putText(

            # Imagem na qual o texto será escrito.
            image,

            # Texto que será exibido.
            text,

            # Define as coordenadas iniciais do texto.
            # X = posição horizontal fixa em 50 pixels.
            # Y = posição vertical calculada anteriormente.
            (50,pos_y),

            # Define o estilo da fonte.
            cv2.FONT_HERSHEY_SIMPLEX,

            # Define a escala do tamanho da fonte.
            1,

            # Define a cor azul no formato BGR.
            (255,0,0),

            # Define a espessura das letras em pixels.
            2
        )


# Cria uma função para desenhar os pontos e as conexões das mãos.
# image = imagem na qual os pontos serão desenhados.
# hand_landmarks = pontos das mãos detectadas.
def draw_hand_landmarks(image,hand_landmarks):

    # Verifica se alguma mão foi encontrada.
    if hand_landmarks:

        # Percorre todas as mãos encontradas pelo MediaPipe.
        # landmarks recebe os pontos de uma mão a cada repetição.
        for landmarks in hand_landmarks:

            # Desenha os pontos da mão e suas conexões.
            mp_drawing.draw_landmarks(

                # Imagem na qual os pontos serão desenhados.
                image,

                # Pontos de referência da mão.
                landmarks,

                # Define quais pontos deverão ser conectados.
                mp_hands.HAND_CONNECTIONS,

                # Configura a aparência dos pontos da mão.
                # DrawingSpec significa "especificação de desenho".
                mp_drawing.DrawingSpec(

                    # Define a cor rosa dos pontos no formato BGR.
                    color=(203, 192, 255),

                    # Define a espessura do contorno dos pontos.
                    thickness=2,

                    # Define o raio dos círculos em pixels.
                    circle_radius=5
                ),

                # Configura a aparência das linhas
                # que conectam os pontos da mão.
                mp_drawing.DrawingSpec(

                    # Define a cor verde das conexões.
                    color=(0, 255, 0),

                    # Define a espessura das linhas em pixels.
                    thickness=3
                )
            )


# Repete o programa continuamente até mandarmos parar.
while True:

    # Captura uma imagem da câmera.
    # success = indica se a captura funcionou (True ou False).
    # image = armazena a imagem capturada.
    success,image = cap.read()


    # Verifica se houve uma falha na captura da imagem.
    if not success:

        # Mostra uma mensagem de erro no terminal.
        print("Não foi possível capturar a imagem na câmera.")

        # Encerra o laço de repetição.
        break


    # Espelha horizontalmente a imagem capturada.
    # 1 = inversão horizontal.
    image = cv2.flip(image,1)


    # Converte a imagem do formato BGR para RGB.
    # O MediaPipe espera receber a imagem no formato RGB.
    image_rgb = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)


    # Envia a imagem para o MediaPipe detectar e rastrear mãos.
    # results armazena os resultados obtidos durante a análise.
    results = hands.process(image_rgb)


    # Guarda os pontos de referência das mãos encontradas.
    # Cada mão detectada possui 21 pontos.
    hand_landmarks = results.multi_hand_landmarks


    # Guarda as informações sobre a classificação das mãos.
    # Handedness indica se a mão é direita ou esquerda.
    # Cada classificação corresponde a uma mão detectada.
    handeness = results.multi_handedness


    # Chama a função responsável por desenhar os pontos
    # e as conexões das mãos sobre a imagem.
    draw_hand_landmarks(image,hand_landmarks)


    # Verifica se existem pontos das mãos detectadas
    # e informações sobre suas classificações.
    # O operador and exige que ambas as condições sejam verdadeiras.
    if hand_landmarks and handeness:


        # Percorre as informações de todas as mãos detectadas.
        # enumerate() retorna o índice e o elemento simultaneamente.
        # hand_no = índice da mão detectada.
        # hand_info = informações sobre a classificação da mão.
        for hand_no, hand_info in enumerate(handeness):


            # Obtém a classificação da mão atual.
            # classification[0] = acessa a primeira classificação.
            # label = retorna o texto da classificação.
            # "Right" = mão direita.
            # "Left" = mão esquerda.
            hand_label = hand_info.classification[0].label


            # Chama a função responsável por contar os dedos levantados.
            # Envia a imagem, os pontos das mãos, o índice da mão
            # e a informação se ela é direita ou esquerda.
            count_fingers(image, hand_landmarks, hand_no, hand_label)


    # Exibe a imagem em uma janela chamada "Controlador de Midia".
    cv2.imshow("Controlador de Midia",image)


    # Aguarda aproximadamente 1 milissegundo
    # e verifica se alguma tecla foi pressionada.
    key = cv2.waitKey(1)


    # Verifica se a tecla Espaço foi pressionada.
    # 32 = código correspondente à tecla Espaço.
    if key == 32:

        # Encerra o laço de repetição.
        break


# Encerra o detector de mãos do MediaPipe.
hands.close()

# Desliga e libera a câmera.
cap.release()

# Fecha todas as janelas abertas pelo OpenCV.
cv2.destroyAllWindows()