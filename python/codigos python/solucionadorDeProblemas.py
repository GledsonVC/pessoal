def perguntar(texto):
    while True:
        resp = input(f"{texto} (s/n): ").strip().lower()
        if resp in ("s", "sim"):
            return "sim"
        elif resp in ("n", "nao", "não"):
            return "nao"
        else:
            print("Responda apenas com 'sim' ou 'nao'.")


def se_fodeu():
    while True:
        print("\nSE FODEU.")
        culpar = perguntar("Dá pra jogar a culpa em alguém?")
        if culpar == "sim":
            print("\nSEM PROBLEMAS")
            break
        elif culpar == "nao":
            continue


print("=== SOLUCIONADOR DE PROBLEMAS ===\n")

funciona = perguntar("A bagaça funciona?")

if funciona == "sim":
    print("\nNEM MEXA.")
    print("SEM PROBLEMAS")

elif funciona == "nao":
    fodeu_treco = perguntar("Você que fodeu com o treco?")

    if fodeu_treco == "sim":
        print("\nSEU IMBECIL")
        alguem_sabe = perguntar("Alguém sabe que foi você?")

        if alguem_sabe == "sim":
            se_fodeu()
        elif alguem_sabe == "nao":
            print("\nESCONDA.")
            print("SEM PROBLEMAS")

    elif fodeu_treco == "nao":
        pode_culpar = perguntar("Alguém pode te culpar?")

        if pode_culpar == "sim":
            se_fodeu()
        elif pode_culpar == "nao":
            print("\nENTÃO FODA-SE")
            print("SEM PROBLEMAS")
