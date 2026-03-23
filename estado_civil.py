opcao = input("===Digite a opcao desejada===\n" \
"S. solteiro\n" \
"C. casado\n" \
"D  divorciado\n" \
"V. viuvo\n" \
"O. outros\n").upper()

if opcao == "S":
    print(f"Você é Solteiro(a)")

elif opcao == "C":
    print(f"Você é Casado(a)")

elif opcao == "D":
    print(f"Você é Divorciado(a)")

elif opcao == "V":
    print(f"Você é Viuvo(a)")

elif opcao == "O":
    print(f"A sua sitiuação é Outros")

else: 
    print("Opção inválida")

