import tkinter as tk
# Ajuste a importação se 'calculadora.py' estiver em uma subpasta como 'src'
# from src.calculadora import calculadora 
from calculadora import calculadora 

class CalculadoraGUI:
    def __init__(self, master):
        self.master = master
        master.title("Calculadora Profissional")
        
        # --- DEFINIÇÕES DE ESTILO ---
        self.COR_FUNDO = '#f0f0f0'  # Cinza claro para o fundo
        self.COR_DISPLAY = '#2c3e50' # Azul escuro para o display
        self.COR_NUMEROS = '#ecf0f1' # Cinza quase branco para botões de números
        self.COR_OPERACAO = '#e67e22' # Laranja para operadores
        self.COR_IGUAL = '#2ecc71' # Verde para o botão de igual
        self.COR_CLEAR = '#e74c3c' # Vermelho para o botão 'C'
        
        # Configurar o fundo principal
        master.configure(bg=self.COR_FUNDO)
        
        # 1. Inicializa a lógica da calculadora
        self.calc_logic = calculadora()
        
        # 2. Variável para armazenar e exibir o texto
        self.display_text = tk.StringVar()
        self.display_text.set("") 
        
        # 3. Componente de Display (Exibição de resultado/entrada)
        self.display = tk.Entry(master, textvariable=self.display_text, 
                                font=('Arial', 28, 'bold'), 
                                bd=0, 
                                bg=self.COR_DISPLAY, 
                                fg='white', # Texto branco no display escuro
                                relief=tk.FLAT, 
                                justify='right',
                                insertbackground='white') # Cor do cursor
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=(15, 10), sticky="nsew")

        # 4. Definição e criação dos botões
        botoes = [
            ('C', 1, 0, self.COR_CLEAR), ('/', 1, 3, self.COR_OPERACAO), 
            ('7', 2, 0, self.COR_NUMEROS), ('8', 2, 1, self.COR_NUMEROS), ('9', 2, 2, self.COR_NUMEROS), ('*', 2, 3, self.COR_OPERACAO),
            ('4', 3, 0, self.COR_NUMEROS), ('5', 3, 1, self.COR_NUMEROS), ('6', 3, 2, self.COR_NUMEROS), ('-', 3, 3, self.COR_OPERACAO),
            ('1', 4, 0, self.COR_NUMEROS), ('2', 4, 1, self.COR_NUMEROS), ('3', 4, 2, self.COR_NUMEROS), ('+', 4, 3, self.COR_OPERACAO),
            ('0', 5, 0, self.COR_NUMEROS), ('.', 5, 1, self.COR_NUMEROS), ('=', 5, 2, self.COR_IGUAL)
        ]

        # Criação dos botões com os novos estilos
        for (text, row, col, color) in botoes:
            # Configura a ação do botão
            if text == '=':
                command = self.calcular_resultado
            elif text == 'C':
                command = self.limpar_display
            else:
                command = lambda t=text: self.clicar_botao(t)
            
            # Ajuste de columnspan para o botão 'igual' se for o caso
            colspan = 1
            fg_color = 'white' if color in (self.COR_OPERACAO, self.COR_IGUAL, self.COR_CLEAR) else '#333333'
            
            # Cria o botão e o posiciona
            b = tk.Button(master, text=text, 
                          font=('Arial', 18), 
                          bg=color, 
                          fg=fg_color,
                          activebackground=color,
                          bd=0, # Remove a borda padrão
                          padx=20, pady=20, 
                          command=command)
            
            b.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=3, pady=3)
            
        # Configurar expansão das colunas e linhas
        for i in range(6): master.grid_rowconfigure(i, weight=1)
        for i in range(4): master.grid_columnconfigure(i, weight=1)


    # --- Métodos de Lógica da GUI (Os mesmos da versão anterior) ---

    def limpar_display(self):
        """Limpa o display e prepara para nova operação."""
        self.display_text.set("")

    def clicar_botao(self, valor):
        """Adiciona o valor ao display."""
        current_text = self.display_text.get()
        # Adiciona lógica básica para evitar múltiplos zeros no início e múltiplos pontos
        if valor == '0' and current_text == '0':
            return
        if valor == '.' and '.' in current_text.split()[-1] if current_text else False:
            return
            
        self.display_text.set(current_text + str(valor))
        
    def calcular_resultado(self):
        """
        Avalia a expressão no display.
        ⚠️ Mantém 'eval' por enquanto para a funcionalidade completa da GUI,
        mas o ideal é usar a lógica BDD (self.calc_logic) conforme discutido.
        """
        expressao = self.display_text.get()
        try:
            # Substitui o 'eval' pela lógica real de parseamento e chamada da sua classe
            resultado = eval(expressao) # Substitua isso!
            self.display_text.set(resultado)
            
        except ZeroDivisionError:
            self.display_text.set("Erro: Divisão por 0")
        except Exception:
            self.display_text.set("Erro Sintaxe")


# --- Execução da Aplicação ---
if __name__ == "__main__":
    root = tk.Tk()
    app = CalculadoraGUI(root)
    # Define um tamanho mínimo para a janela
    root.minsize(300, 450)
    root.mainloop()