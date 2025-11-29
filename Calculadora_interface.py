import tkinter as tk

# Funções para cada operação
def somar():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        resultado.config(text=f"Resultado: {num1 + num2}")
    except ValueError:
        resultado.config(text="Erro! Digite números válidos.")

def subtrair():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        resultado.config(text=f"Resultado: {num1 - num2}")
    except ValueError:
        resultado.config(text="Erro! Digite números válidos.")

def multiplicar():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        resultado.config(text=f"Resultado: {num1 * num2}")
    except ValueError:
        resultado.config(text="Erro! Digite números válidos.")

def dividir():
    try:
        num1 = float(entry_num1.get())
        num2 = float(entry_num2.get())
        if num2 == 0:
            resultado.config(text="Erro! Não é possível dividir por zero.")
        else:
            resultado.config(text=f"Resultado: {num1 / num2}")
    except ValueError:
        resultado.config(text="Erro! Digite números válidos.")

# Configuração da interface gráfica
root = tk.Tk()
root.title("Calculadora")

# Configuração dos widgets
label_num1 = tk.Label(root, text="Primeiro número:")
label_num1.pack()

entry_num1 = tk.Entry(root)
entry_num1.pack()

label_num2 = tk.Label(root, text="Segundo número:")
label_num2.pack()

entry_num2 = tk.Entry(root)
entry_num2.pack()

# Botões para as operações
botao_somar = tk.Button(root, text="Somar", command=somar)
botao_somar.pack()

botao_subtrair = tk.Button(root, text="Subtrair", command=subtrair)
botao_subtrair.pack()

botao_multiplicar = tk.Button(root, text="Multiplicar", command=multiplicar)
botao_multiplicar.pack()

botao_dividir = tk.Button(root, text="Dividir", command=dividir)
botao_dividir.pack()

# Label para mostrar o resultado
resultado = tk.Label(root, text="Resultado: ")
resultado.pack()

# Executar a interface gráfica
root.mainloop()
