nomes = []
medias = []

while True:
    print("\n===== SISTEMA DE NOTAS DA TURMA =====")
    print("1 - Cadastrar aluno")
    print("2 - Mostrar alunos")
    print("3 - Remover aluno")
    print("4 - Relatório final")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    # CADASTRAR ALUNO
    if opcao == "1":
        nome = input("Nome do aluno: ").strip()

        if nome in nomes:
            print("Aluno já cadastrado!")
        else:
            soma = 0

            for i in range(1, 4):
                while True:
                    nota = float(input(f"Digite a {i}ª nota: "))

                    if 0 <= nota <= 10:
                        soma += nota
                        break
                    else:
                        print("Nota inválida! Digite um valor entre 0 e 10.")

            media = soma / 3

            nomes.append(nome)
            medias.append(media)

            print("Aluno cadastrado com sucesso!")

    # MOSTRAR ALUNOS
    elif opcao == "2":
        if len(nomes) == 0:
            print("Nenhum aluno cadastrado.")
        else:
            print("\n===== LISTA DE ALUNOS =====")

            for i in range(len(nomes)):
                if medias[i] >= 6:
                    situacao = "Aprovado"
                else:
                    situacao = "Reprovado"

                print(f"Nome: {nomes[i]}")
                print(f"Média: {medias[i]:.2f}")
                print(f"Situação: {situacao}")
                print("-" * 30)

    # REMOVER ALUNO
    elif opcao == "3":
        nome = input("Digite o nome do aluno para remover: ").strip()

        if nome in nomes:
            posicao = nomes.index(nome)

            nomes.pop(posicao)
            medias.pop(posicao)

            print("Aluno removido com sucesso!")
        else:
            print("Aluno não encontrado.")

    # RELATÓRIO FINAL
    elif opcao == "4":
        if len(nomes) == 0:
            print("Nenhum aluno cadastrado.")
        else:
            total_alunos = len(nomes)

            aprovados = 0
            reprovados = 0

            soma_medias = 0

            maior_media = medias[0]
            menor_media = medias[0]

            aluno_maior = nomes[0]
            aluno_menor = nomes[0]

            for i in range(len(medias)):
                soma_medias += medias[i]

                if medias[i] >= 6:
                    aprovados += 1
                else:
                    reprovados += 1

                if medias[i] > maior_media:
                    maior_media = medias[i]
                    aluno_maior = nomes[i]

                if medias[i] < menor_media:
                    menor_media = medias[i]
                    aluno_menor = nomes[i]

            media_geral = soma_medias / total_alunos

            print("\n===== RELATÓRIO FINAL =====")
            print(f"Total de alunos: {total_alunos}")
            print(f"Aprovados: {aprovados}")
            print(f"Reprovados: {reprovados}")
            print(f"Média geral da turma: {media_geral:.2f}")
            print(f"Maior média: {aluno_maior} ({maior_media:.2f})")
            print(f"Menor média: {aluno_menor} ({menor_media:.2f})")

    # SAIR
    elif opcao == "5":
        print("Sistema encerrado.")
        break

    # OPÇÃO INVÁLIDA
    else:
        print("Opção inválida! Tente novamente.")