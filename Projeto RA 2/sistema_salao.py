import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import json
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

rosa_escuro = "#a64d79"
fundo_rosinha = "#fff0f6"
rosa_claro = "#ffe6f0"
branco = "#ffffff"

def estilizar_entry(entry):
    entry.configure(
        bg=branco,
        fg="black",
        relief="solid",
        bd=1,
        font=("Helvetica", 11),
        insertbackground="black",
        highlightthickness=0,
    )

def estilizar_botao(botao, largura=25, altura=2):
    botao.configure(
        bg=rosa_claro,
        fg=rosa_escuro,
        activebackground=rosa_claro,
        activeforeground=rosa_escuro,
        relief="solid",
        bd=1,
        font=("Helvetica", 11, "bold"),
        cursor="hand2",
        highlightthickness=1,
        highlightbackground=rosa_escuro,
        highlightcolor=rosa_escuro,
        width=largura,
        height=altura,
    )

def enviar_email(destinatario, procedimento, data, horario):
    remetente = "luanaestefani337@gmail.com"
    senha = "kkxf arct kadi wdmw"

    mensagem = MIMEMultipart()
    mensagem["From"] = remetente
    mensagem["To"] = destinatario
    mensagem["Subject"] = "Confirmação do seu agendamento - HoneyBeauty"

    corpo = f"""
Olá, obrigada por agendar conosco na HoneyBeauty!

Aqui estão os detalhes do seu agendamento:

Procedimento: {procedimento}
Data: {data}
Horário: {horario}

Endereço do salão: R. Imac. Conceição, 1155 - Prado Velho, Curitiba - PR, 80215-901

Esperamos você!

Atenciosamente,
Equipe HoneyBeauty
    """

    mensagem.attach(MIMEText(corpo, "plain"))

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as servidor:
            servidor.login(remetente, senha)
            servidor.send_message(mensagem)
    except:
        pass

def abrir_cadastro():
    janela_login.withdraw()
    criar_tela_cadastro()

def voltar_login(janela_cadastro):
    janela_cadastro.destroy()
    janela_login.deiconify()

def criar_tela_cadastro():
    janela_cadastro = tk.Toplevel()
    janela_cadastro.title("HoneyBeauty - Cadastro")
    janela_cadastro.geometry("400x500")
    janela_cadastro.configure(bg=fundo_rosinha)

    titulo_cadastro = tk.Label(janela_cadastro, text="Crie sua conta no HoneyBeauty", bg=fundo_rosinha, font=("Helvetica", 14, "bold"), fg=rosa_escuro)
    titulo_cadastro.pack(pady=20)

    frame_campos = tk.Frame(janela_cadastro, bg=fundo_rosinha)
    frame_campos.pack(pady=10)

    campos = []

    for label_texto in ["Nome completo:", "E-mail:", "Número de celular:", "Senha:", "Confirmar senha:"]:
        label = tk.Label(frame_campos, text=label_texto, bg=fundo_rosinha, fg=rosa_escuro)
        label.pack(anchor="w", pady=5)

        entry = tk.Entry(frame_campos)
        if "Senha" in label_texto:
            entry.config(show="*")
        estilizar_entry(entry)
        entry.pack(pady=5, ipady=6)
        campos.append(entry)

    nome_entry, email_entry2, telefone_entry, senha_entry2, confirmar_senha_entry = campos

    def cadastrar():
        nome = nome_entry.get()
        email = email_entry2.get()
        telefone = telefone_entry.get()
        senha = senha_entry2.get()
        confirmar_senha = confirmar_senha_entry.get()

        if not (nome and email and telefone and senha and confirmar_senha):
            messagebox.showwarning("Erro", "Preencha todos os campos.")
            return
        if senha != confirmar_senha:
            messagebox.showwarning("Erro", "As senhas não coincidem.")
            return

        cliente = {"nome": nome, "email": email, "telefone": telefone, "senha": senha}

        if os.path.exists("clientes.json"):
            with open("clientes.json", "r") as f:
                dados = json.load(f)
        else:
            dados = []

        for c in dados:
            if c["email"] == email:
                messagebox.showwarning("Erro", "Este e-mail já está cadastrado.")
                return

        dados.append(cliente)

        with open("clientes.json", "w") as f:
            json.dump(dados, f, indent=4)

        messagebox.showinfo("Sucesso", "Cadastro realizado com sucesso!")
        janela_cadastro.destroy()
        abrir_agendamento(email)

    frame_botao = tk.Frame(janela_cadastro, bg=fundo_rosinha)
    frame_botao.pack(pady=20)

    cadastrar_btn = tk.Button(frame_botao, text="Cadastrar", command=cadastrar)
    estilizar_botao(cadastrar_btn)
    cadastrar_btn.config(width=20)
    cadastrar_btn.pack()

    login_texto = tk.Label(janela_cadastro, text="Já possui uma conta? Login", fg=rosa_escuro, bg=fundo_rosinha, cursor="hand2")
    login_texto.pack()
    login_texto.bind("<Button-1>", lambda e: voltar_login(janela_cadastro))

def validar_login():
    email = email_entry.get()
    senha = senha_entry.get()

    if not (email and senha):
        messagebox.showwarning("Erro", "Preencha todos os campos.")
        return

    if not os.path.exists("clientes.json"):
        messagebox.showwarning("Erro", "Nenhum usuário cadastrado.")
        return

    with open("clientes.json", "r") as f:
        dados = json.load(f)

    for cliente in dados:
        if cliente["email"] == email and cliente["senha"] == senha:
            abrir_agendamento(email)
            return

    messagebox.showerror("Erro", "E-mail ou senha incorretos.")

def abrir_agendamento(email_cliente):
    janela_login.withdraw()

    janela_agendamento = tk.Toplevel()
    janela_agendamento.title("HoneyBeauty - Agendamento")
    janela_agendamento.geometry("400x400")
    janela_agendamento.configure(bg=fundo_rosinha)

    titulo = tk.Label(janela_agendamento, text="Agendamentos", font=("Helvetica", 12, "bold"), fg=rosa_escuro, bg=fundo_rosinha)
    titulo.pack(pady=10)

    descricao = tk.Label(janela_agendamento, text="Agende aqui seu próximo procedimento", bg=fundo_rosinha, fg=rosa_escuro)
    descricao.pack(pady=5)

    procedimentos = [
        "Alongamento de unha",
        "Manicure em gel",
        "Pedicure em gel",
        "Alongamento de cílios",
        "Lash lifting",
        "Brown lamination",
        "Design de sobrancelhas",
        "Design de sobrancelhas com henna",
        "Spa de pés",
        "Depilação com cera"
    ]

    procedimento_label = tk.Label(janela_agendamento, text="Procedimento:", bg=fundo_rosinha, fg=rosa_escuro)
    procedimento_label.pack()
    procedimento_var = tk.StringVar()
    procedimento_combo = ttk.Combobox(janela_agendamento, textvariable=procedimento_var, values=procedimentos, state="readonly", width=28)
    procedimento_combo.pack(pady=5, ipady=6)

    datas_disponiveis = ["20/06/2025", "21/06/2025", "22/06/2025", "23/06/2025"]
    data_label = tk.Label(janela_agendamento, text="Datas disponíveis:", bg=fundo_rosinha, fg=rosa_escuro)
    data_label.pack()
    data_var = tk.StringVar()
    data_combo = ttk.Combobox(janela_agendamento, textvariable=data_var, values=datas_disponiveis, state="readonly", width=28)
    data_combo.pack(pady=5, ipady=6)

    horarios_disponiveis = ["09:00", "10:00", "11:00", "14:00", "15:00", "16:00"]
    horario_label = tk.Label(janela_agendamento, text="Horários disponíveis:", bg=fundo_rosinha, fg=rosa_escuro)
    horario_label.pack()
    horario_var = tk.StringVar()
    horario_combo = ttk.Combobox(janela_agendamento, textvariable=horario_var, values=horarios_disponiveis, state="readonly", width=28)
    horario_combo.pack(pady=5, ipady=6)

    def verificar_campos(*args):
        if procedimento_var.get() and data_var.get() and horario_var.get():
            agendar_btn.config(state="normal")
        else:
            agendar_btn.config(state="disabled")

    procedimento_var.trace("w", verificar_campos)
    data_var.trace("w", verificar_campos)
    horario_var.trace("w", verificar_campos)

    frame_botao = tk.Frame(janela_agendamento, bg=fundo_rosinha)
    frame_botao.pack(pady=20)

    agendar_btn = tk.Button(frame_botao, text="Agendar", state="disabled",
                            command=lambda: agendar(email_cliente, procedimento_var, data_var, horario_var, janela_agendamento))
    estilizar_botao(agendar_btn)
    agendar_btn.pack(ipadx=10, ipady=5)

def agendar(email_cliente, procedimento_var, data_var, horario_var, janela_agendamento):
    procedimento_escolhido = procedimento_var.get()
    data_escolhida = data_var.get()
    horario_escolhido = horario_var.get()

    agendamento = {
        "email": email_cliente,
        "procedimento": procedimento_escolhido,
        "data": data_escolhida,
        "horario": horario_escolhido
    }

    if os.path.exists("agendamentos.json"):
        with open("agendamentos.json", "r") as f:
            dados = json.load(f)
    else:
        dados = []

    dados.append(agendamento)

    with open("agendamentos.json", "w") as f:
        json.dump(dados, f, indent=4)

    enviar_email(email_cliente, procedimento_escolhido, data_escolhida, horario_escolhido)
    janela_agendamento.destroy()
    mostrar_confirmacao(procedimento_escolhido, data_escolhida, horario_escolhido)

def mostrar_confirmacao(procedimento, data, horario):
    janela_confirmacao = tk.Toplevel()
    janela_confirmacao.title("HoneyBeauty - Confirmação")
    janela_confirmacao.geometry("400x250")
    janela_confirmacao.configure(bg=fundo_rosinha)

    mensagem = f"Estamos gratos por agendar conosco!\n\nProcedimento: {procedimento}\nData: {data}\nHorário: {horario}\n\nFoi enviada uma confirmação para o seu e-mail detalhando o agendamento."

    label_mensagem = tk.Label(janela_confirmacao, text=mensagem, bg=fundo_rosinha, fg="black", wraplength=350, justify="center")
    label_mensagem.pack(expand=True, pady=20)

janela_login = tk.Tk()
janela_login.title("HoneyBeauty - Login")
janela_login.geometry("400x430")
janela_login.configure(bg=fundo_rosinha)

menu_frame = tk.Frame(janela_login, bg=fundo_rosinha)
menu_frame.pack(anchor="ne", padx=15, pady=15)

cadastre_se_btn = tk.Button(menu_frame, text="Cadastre-se", command=abrir_cadastro)
estilizar_botao(cadastre_se_btn)
cadastre_se_btn.config(width=20)
cadastre_se_btn.pack()

nome_salao = tk.Label(janela_login, text="HoneyBeauty", bg=fundo_rosinha, fg=rosa_escuro, font=("Segoe Script", 28, "bold italic"))
nome_salao.pack(pady=(20, 10))

descricao = tk.Label(janela_login, text="O jeito mais fácil de agendar serviços de beleza e bem-estar",
                     bg=fundo_rosinha, fg=rosa_escuro, font=("Helvetica", 14, "bold"), wraplength=350, justify="center")
descricao.pack(pady=(0, 30))

quadro_login = tk.Frame(janela_login, bg=fundo_rosinha, highlightbackground="black", highlightthickness=1, bd=0)
quadro_login.pack(padx=50, pady=0, ipady=10, fill="x")

login_label = tk.Label(quadro_login, text="Login", bg=fundo_rosinha, fg="black", font=("Helvetica", 12, "bold"))
login_label.place(x=10, y=10)

email_label = tk.Label(quadro_login, text="E-mail:", bg=fundo_rosinha, fg=rosa_escuro, font=("Helvetica", 11))
email_label.pack(anchor="w", padx=40, pady=(30, 5))

email_entry = tk.Entry(quadro_login)
estilizar_entry(email_entry)
email_entry.pack(padx=40, pady=(0, 15), ipady=10, fill="x")

senha_label = tk.Label(quadro_login, text="Senha:", bg=fundo_rosinha, fg=rosa_escuro, font=("Helvetica", 11))
senha_label.pack(anchor="w", padx=40, pady=(0, 5))

senha_entry = tk.Entry(quadro_login, show="*")
estilizar_entry(senha_entry)
senha_entry.pack(padx=40, pady=(0, 15), ipady=10, fill="x")

frame_botao = tk.Frame(janela_login, bg=fundo_rosinha)
frame_botao.pack(pady=20)

entrar_btn = tk.Button(frame_botao, text="Entrar", command=validar_login)
estilizar_botao(entrar_btn)
entrar_btn.pack()

janela_login.mainloop()