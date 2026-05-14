import json

def getChatbotResponse():
    responses = {
        "oi": "Olá, como posso ajudar?",
        "tchau": "Foi bom te conhecer!"
    }

    message = input("Digite uma mensagem:")

    print(responses[message])

def getMessageSentiment():
    positiveWords = ["bom", "ótimo"]
    negativeWords = ["ruim", "péssimo"]

    message = input("Informe uma frase:").lower()

    moodCount = 0

    words = message.split(" ")

    for word in words:
        if word in positiveWords:
            moodCount+=1
        elif word in negativeWords:
            moodCount-=1
        
    if moodCount > 0:
        print("A mensagem é positiva")
    elif moodCount < 0:
        print("A mensagem é negativa")
    else:
        print("A mensagem é neutra")

def getMovieRecomendation():
    genre = input("Informe um gênero de filme:")

    match(genre):
        case "ação": print("John Wick"),
        case "terror": print("When Evil Lurks"),
        case "Comédia": print("Como eu era antes de você")

def getChatbotResponses():
    responses = {
        "oi": "Olá, como posso ajudar?",
        "tchau": "Foi bom te conhecer!"
    }

    print(json.dumps(responses, ensure_ascii=False, indent=3))

def saveQuestion():
    message = input("Digite uma mensagem:")

    logFile = open("historico_ia.txt", "a")

    logFile.write(f"{message}\n")

    logFile.close()

def getChatbotResponse():
    message = input("Digite uma mensagem:")

    responses = {
        "oi": "Olá!",
        "Como você funciona?": "Utilizo programação e IA",
    }

    if message in responses:
        print(responses[message])
    else:
        print("Não compreendi")

def getChatbotConversation():
    responses = {
        "oi": "Olá!",
        "Como você funciona?": "Utilizo programação e IA",
    }

    message = ""

    while message != "tchau":
        message = input("Digite uma mensagem:")

        if message in responses:
            print(responses[message])
        elif message == "tchau":
            return
        else:
            print("Não compreendi")

def getGradeResult():
    n1 = float(input("Informe a nota 1:"))
    n2 = float(input("Informe a nota 2:"))
    n3 = float(input("Informe a nota 3:"))

    average = (n1 + n2 + n3)/3

    if average >= 9:
        print("Excelente desempenho")
    elif average >= 7:
        print("Bom Desempenho")
    else:
        print("Desempenho insuficiente")

def main():
    getGradeResult()

if __name__ == "__main__":
    main()