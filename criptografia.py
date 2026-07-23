def validacao():
  validacao = False

  
  while validacao != True:
    frase = input("Digite a palavra(até 9 letras): ")
    lista_caracter = []

    for c in frase:
      lista_caracter.append(c) ##adiciona no vetor

    if not frase: ##se frase estiver vazia
      validacao = False
      print("Sua frase está vazia")

    elif not frase.isalpha():
      validacao = False
      print("Digite apenas letras")

    elif(len(lista_caracter) > 9): ## se a frase tiver mais de 9 letras
      validacao = False
      print("Sua frase é muito grande")

    else:
      print("Sua frase é válida!")
      validacao = True
      return validacao
      

  

def criptografar():
    validado = validacao()

    print(validado)
    




while True:
  opcao = input("""
      
      1. Criptografar uma palavra
      2. Descriptografar uma palavra
      -------------------------------
      ORIENTAÇÃO/AJUDA

      3. Como funciona a Criptografia de Hill?
      4. Como escolher uma chave válida?
      -------------------------------

      5 - Sair

      Escolha a opção que deseja: """)

  match opcao:
    case "1":
      criptografar()
      

    case "2":
      print("2")
      

    case "3":
      print("3")
      
    
    case "4":
      print("4")
    
    case "5":
      print("Saindo...")
      break
