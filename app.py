import os
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

ARQUIVO = "humor.csv"

def garantir_arquivos():
    if not os.path.exists(ARQUIVO):
        df = pd.DataFrame(columns=["data", "humor", "energia", "comentario"])
        df.to_csv(ARQUIVO, index=False)

def carregar_dados():
    return pd.read_csv(ARQUIVO)

def salvar_registros(data, humor, energia, notas):
    df = carregar_dados()
    novo = {"data": data, "humor": humor, "energia": energia, "comentario": notas}
    df = pd.concat([df, pd.DataFrame([novo])], ignore_index=True)
    df.to_csv(ARQUIVO, index=False)
    print("Registro salvo com sucesso!")

def registrar():
    hoje = datetime.now().strftime("%Y-%m-%d")
    print(f"\nData: {hoje}")
    print("Humores sugeridos: feliz, cansado, ansioso, calmo, motivado, triste, estressado")
    humor = input("Como você está se sentindo? ").strip().lower()

    while True:
        try:
            energia = int(input("Nível de energia (0 a 10): ").strip())
            if 0 <= energia <= 10:
                break
            else:
                print("Digite um número entre 0 e 10.")
        except ValueError:
            print("Digite um número válido.")

    notas = input("Quer adicionar alguma nota? (opcional) ").strip()
    salvar_registros(hoje, humor, energia, notas)

def estatisticas():
    df = carregar_dados()
    if df.empty:
        print("\nNenhum registro ainda.")
        return

    df["data"] = pd.to_datetime(df["data"])
    df["dia_semana"] = df["data"].dt.day_name()

    total = len(df)
    humor_freq = df["humor"].value_counts().idxmax()
    energia_media = df["energia"].mean()

    print("\n=== Estatísticas ===")
    print(f"Total de registros: {total}")
    print(f"Humor mais frequente: {humor_freq}")
    print(f"Média de energia: {energia_media:.2f}")

    print("\nRegistros por dia da semana:")
    print(df["dia_semana"].value_counts())

def grafico():
    df = carregar_dados()
    if df.empty:
        print("\nNenhum registro para mostrar.")
        return

    df["data"] = pd.to_datetime(df["data"])

    plt.figure(figsize=(10, 4))
    plt.plot(df["data"], df["energia"], marker="o")
    plt.title("Energia ao longo do tempo")
    plt.xlabel("Data")
    plt.ylabel("Energia (0–10)")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(8, 4))
    df["humor"].value_counts().plot(kind="bar", color="skyblue")
    plt.title("Frequência de humores")
    plt.xlabel("Humor")
    plt.ylabel("Quantidade")
    plt.tight_layout()
    plt.show()

def sugestoes():
    df = carregar_dados()
    if df.empty:
        print("\nRegistre alguns dias para gerar sugestões.")
        return

    df["data"] = pd.to_datetime(df["data"])
    df["dia_semana"] = df["data"].dt.day_name()

    energia_por_dia = df.groupby("dia_semana")["energia"].mean().sort_values()
    humor_freq = df["humor"].value_counts()

    print("\n=== Sugestões ===")

    dia_baixa = energia_por_dia.index[0]
    val_baixa = energia_por_dia.iloc[0]
    print(f"Dia com menor energia: {dia_baixa} (média {val_baixa:.1f})")
    print("Dica: planeje tarefas leves e pausas nesse dia.")

    dia_alta = energia_por_dia.index[-1]
    val_alta = energia_por_dia.iloc[-1]
    print(f"\nDia com maior energia: {dia_alta} (média {val_alta:.1f})")
    print("Dica: aproveite para atividades criativas ou exercícios.")

    humor_top = humor_freq.idxmax()
    qtd_top = humor_freq.iloc[0]
    print(f"\nHumor mais frequente: {humor_top} ({qtd_top} registros)")
    if humor_top in ["estressado", "ansioso", "triste", "cansado"]:
        print("Dica: inclua pausas, respiração, caminhadas curtas ou música relaxante.")
    else:
        print("Dica: mantenha hábitos que sustentem esse estado (sono, alimentação, rotina).")

def salvar_graficos():
    df = carregar_dados()
    if df.empty:
        print("\nNenhum registro para salvar gráficos.")
        return

    df["data"] = pd.to_datetime(df["data"])

    plt.figure(figsize=(10, 4))
    plt.plot(df["data"], df["energia"], marker="o")
    plt.title("Energia ao longo do tempo")
    plt.xlabel("Data")
    plt.ylabel("Energia (0–10)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("energia_tempo.png")
    print("Gráfico 'energia_tempo.png' salvo.")

    plt.figure(figsize=(8, 4))
    df["humor"].value_counts().plot(kind="bar", color="skyblue")
    plt.title("Frequência de humores")
    plt.xlabel("Humor")
    plt.ylabel("Quantidade")
    plt.tight_layout()
    plt.savefig("frequencia_humores.png")
    print("Gráfico 'frequencia_humores.png' salvo.")

def menu():
    print("\n1. Registrar humor")
    print("2. Ver estatisticas")
    print("3. Ver grafico")
    print("4. Sugestões")
    print("5. Salvar gráficos")
    print("6. Sair")

def main():
    garantir_arquivos()
    while True:
        menu()
        opc = input("Escolha uma opção: ")
        if opc == "1":
            registrar()
        elif opc == "2":
            estatisticas()
        elif opc == "3":
            grafico()
        elif opc == "4":
            sugestoes()
        elif opc == "5":
            salvar_graficos()
        elif opc == "6":
            print("Flw felas!!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
