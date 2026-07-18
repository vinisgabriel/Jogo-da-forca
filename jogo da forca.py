import random
import tkinter as tk
from tkinter import messagebox

# Banco de dados com substantivos primitivos
LISTA_PALAVRAS = [
    'abacate', 'abacaxi', 'abelha', 'abobora', 'abrigo', 'academia', 'acao', 'aceno', 'acesso', 'acidente',
    'acido', 'aco', 'acordo', 'adesivo', 'adjetivo', 'adulto', 'afeto', 'agenda', 'agente', 'agua',
    'aguia', 'agulha', 'ajuda', 'alarme', 'alavanca', 'albergue', 'album', 'alcance', 'alcool', 'aldeia',
    'alecrim', 'alegria', 'alface', 'alfinete', 'algodao', 'alianca', 'alicerce', 'alicate', 'alimento', 'alivio',
    'alma', 'almofada', 'almoco', 'alta', 'altitude', 'altura', 'aluguel', 'aluno', 'alvo', 'amanha',
    'amarelo', 'amor', 'amostra', 'ampulheta', 'anagrama', 'analise', 'ancora', 'andar', 'anel', 'anfibio',
    'anjo', 'ano', 'antena', 'antologia', 'anuncio', 'anzol', 'apagador', 'aparelho', 'apartamento', 'apelo',
    'apito', 'aplauso', 'apoio', 'aposta', 'aprendiz', 'aquario', 'arquivo', 'areia', 'arena', 'argila',
    'argumento', 'arma', 'armadilha', 'armario', 'aroma', 'arroz', 'arte', 'artigo', 'artista', 'asfalto',
    'asia', 'asilo', 'asno', 'aspargo', 'aspecto', 'aspirina', 'assalto', 'assento', 'assinatura', 'assunto',
    'astro', 'astronauta', 'ataque', 'atleta', 'atmosfera', 'ato', 'atol', 'atomo', 'atracao', 'atraso',
    'atriz', 'atualidade', 'atum', 'audacia', 'audio', 'auditorio', 'aula', 'aumento', 'aurora', 'ausencia',
    'australia', 'auto', 'automovel', 'autonomia', 'autor', 'autoridade', 'avalanche', 'avanco', 'avental', 'avenida',
    'aventura', 'avestruz', 'aviao', 'aviso', 'axila', 'azul', 'azulejo', 'baba', 'bacalhau', 'bacia',
    'bacon', 'bafometro', 'bagagem', 'bagre', 'bairro', 'baixa', 'baile', 'bainha', 'baioneta', 'baoba',
    'baque', 'baralho', 'barba', 'barbante', 'barco', 'barulho', 'bata', 'batata', 'batedeira', 'bateria',
    'batom', 'batismo', 'batida', 'baunilha', 'bazar', 'bebe', 'bebida', 'beco', 'beijo', 'beleza',
    'belga', 'beliche', 'bem', 'bencao', 'beneficio', 'bengala', 'bento', 'berco', 'berinjela', 'berlinda',
    'bermuda', 'berro', 'besouro', 'besta', 'bexiga', 'bezerro', 'biblia', 'bicarbonato', 'biceps', 'bicho',
    'bicicleta', 'bico', 'bife', 'bigode', 'bigorna', 'bijuteria', 'bilhar', 'bilhete', 'bilhao', 'binoculo',
    'biombo', 'biopsia', 'biotopo', 'bipede', 'biquini', 'birra', 'biscoito', 'bisneto', 'bisonte', 'bispo',
    'bisturi', 'bitola', 'blazer', 'bloco', 'bloqueio', 'blusa', 'boa', 'boato', 'bobina', 'bobo',
    'boca', 'bocado', 'bocal', 'bocejo', 'boda', 'bode', 'bodega', 'boia', 'boina', 'bola',
    'bolacha', 'bolada', 'bolha', 'bolo', 'bolsa', 'bolso', 'bom', 'bomba', 'bombom', 'bonanza',
    'bondade', 'bonde', 'boneca', 'boneco', 'bone', 'bonito', 'borboleta', 'borda', 'bordo', 'borracha',
    'bosque', 'bossa', 'bota', 'botao', 'boteco', 'botica', 'botija', 'botox', 'bovino', 'boxe', 'braba',
    'bracelete', 'braco', 'brasa', 'brasao', 'brasil', 'bravura', 'brecha', 'brejo', 'breve', 'briga',
    'brilhante', 'brilho', 'brinco', 'brinde', 'brinquedo', 'brio', 'brisa', 'britador', 'broca', 'broche',
    'bronze', 'broto', 'bruxa', 'bruxo', 'bucal', 'bucha', 'bufe', 'bufalo', 'bufo', 'bugiganga',
    'buque', 'buraco', 'burburinho', 'burgues', 'buriti', 'burla', 'burro', 'busca', 'bussola', 'busto',
    'butano', 'butique', 'buxo', 'buzina', 'buzio', 'caatinga', 'cabaca', 'cabana', 'cabeca', 'cabelo',
    'cabide', 'cabina', 'cabo', 'caboclo', 'cabrita', 'cabrito', 'cacau', 'caceta', 'cachaca', 'cachimbo',
    'cachoeira', 'cachorro', 'cacimba', 'cacique', 'caco', 'cacto', 'cadaver', 'cadeia', 'cadeira', 'caderno',
    'cadete', 'cadinho', 'cafe', 'cafeteira', 'cafta', 'cafua', 'cafezal', 'cafta', 'cais', 'caixa',
    'caixote', 'caju', 'calca', 'calcanhar', 'calda', 'caldo', 'caleidoscopio', 'calice', 'calma', 'calor',
    'calvo', 'cama', 'camada', 'camaleao', 'camara', 'camarao', 'camelo', 'caminhao', 'caminho', 'camisa',
    'camote', 'campa', 'campana', 'campanha', 'campeao', 'campo', 'campus', 'cana', 'canal', 'canana',
    'canario', 'canastra', 'cancao', 'caneca', 'canela', 'caneta', 'canguru', 'canhao', 'canhoto', 'canil',
    'canivete', 'cano', 'canoa', 'canudo', 'canvas', 'caos', 'capa', 'capacete', 'capacho', 'capataz',
    'capela', 'capim', 'capital', 'capitao', 'capitulo', 'capote', 'capsula', 'capuz', 'caqui', 'cara',
    'caracol', 'caramelo', 'caranguejo', 'caras', 'carata', 'carbono', 'carcere', 'cardeal', 'cardume', 'careca',
    'carga', 'carimbo', 'carisma', 'carne', 'carneiro', 'carona', 'carpa', 'carpet', 'carpete',
    'carro', 'carroca', 'carrossel', 'carta', 'cartao', 'cartaz', 'carteira', 'cartilagem', 'cartucho', 'carvao',
    'carvalho', 'casa', 'casaco', 'casal', 'casca', 'cascalho', 'casco', 'casarao', 'casco', 'casta',
    'castanha', 'castelo', 'castor', 'castro', 'casualidade', 'catacumba', 'catalogo', 'catana', 'catarata',
    'catavento',
    'catedra', 'categoria', 'cateto', 'gatilho', 'catodo', 'catuaba', 'cauda', 'caule', 'causa', 'caustico',
    'cautela', 'cavaleiro', 'cavalo', 'caverna', 'cavieta', 'cavilha', 'cebola', 'cedro', 'cegonha', 'cela',
    'celeiro', 'celula', 'celular', 'cimento', 'cenario', 'cenoura', 'censo', 'centauro', 'centeio', 'centelha',
    'centimetro', 'centro', 'cera', 'ceramica', 'cerca', 'cereal', 'cerebro', 'cereja', 'cerne', 'ceroula',
    'certeza', 'certo', 'cerva', 'cerveja', 'cervo', 'cesta', 'cesto', 'cetim', 'cetro', 'ceu',
    'chacal', 'chacara', 'chale', 'chaleira', 'chama', 'chamine', 'guri', 'guria', 'muri', 'baba'
]


class JogoForcaGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Jogo da Forca")
        self.root.geometry("600x700")  # Aumentado para acomodar o desenho
        self.root.configure(bg="#000000")

        self.botoes_letras = {}
        self.reiniciar_jogo()

        self.root.bind("<Key>", self.capturar_teclado)

    def reiniciar_jogo(self):
        self.palavra_secreta = random.choice(LISTA_PALAVRAS).lower().strip()
        self.letras_descobertas = ['_' for _ in self.palavra_secreta]
        self.tentativas_restantes = 6

        for widget in self.root.winfo_children():
            widget.destroy()

        # Título
        self.label_titulo = tk.Label(self.root, text="JOGO DA FORCA", font=("Courier", 20, "bold"), bg="#000000",
                                     fg="#00FF00")
        self.label_titulo.pack(pady=10)

        # Desenho da Forca
        self.canvas_forca = tk.Canvas(self.root, width=200, height=200, bg="#000000", highlightthickness=0)
        self.canvas_forca.pack(pady=5)
        self.atualizar_desenho_forca()

        # Estatísticas / Tentativas
        self.label_tentativas = tk.Label(self.root, text=f"Tentativas restantes: {self.tentativas_restantes}",
                                         font=("Courier", 12), bg="#000000", fg="#00FF00")
        self.label_tentativas.pack()

        # Campo da palavra oculta
        self.label_palavra = tk.Label(self.root, text=" ".join(self.letras_descobertas), font=("Courier", 28, "bold"),
                                      bg="#000000", fg="#00FF00")
        self.label_palavra.pack(pady=15)

        # Botão de Dica
        self.btn_dica = tk.Button(self.root, text="Pedir Dica (-1 Vida)", font=("Courier", 10, "bold"),
                                  bg="#000000", fg="#00FF00", activebackground="#00FF00", activeforeground="#000000",
                                  bd=1, relief=tk.SOLID, command=self.dar_dica)
        self.btn_dica.pack(pady=5)

        # Teclado Virtual
        self.frame_teclado = tk.Frame(self.root, bg="#000000")
        self.frame_teclado.pack(pady=10)

        alfabeto = "abcdefghijklmnopqrstuvwxyz"
        linhas = [alfabeto[0:9], alfabeto[9:18], alfabeto[18:]]

        for r_idx, linha in enumerate(linhas):
            sub_frame = tk.Frame(self.frame_teclado, bg="#000000")
            sub_frame.pack()
            for letra in linha:
                btn = tk.Button(sub_frame, text=letra.upper(), width=4, height=2, font=("Courier", 10, "bold"),
                                bg="#000000", fg="#00FF00", activebackground="#00FF00", activeforeground="#000000",
                                bd=1, relief=tk.SOLID, command=lambda l=letra: self.processar_tentativa(l))
                btn.pack(side=tk.LEFT, padx=3, pady=3)
                self.botoes_letras[letra] = btn

    def atualizar_desenho_forca(self):
        self.canvas_forca.delete("all")
        # Base, poste e travessa superior da forca (sempre visíveis)
        self.canvas_forca.create_line(20, 180, 100, 180, fill="#00FF00", width=3)  # Base
        self.canvas_forca.create_line(50, 180, 50, 20, fill="#00FF00", width=3)  # Poste vertical
        self.canvas_forca.create_line(50, 20, 140, 20, fill="#00FF00", width=3)  # Poste horizontal
        self.canvas_forca.create_line(140, 20, 140, 50, fill="#00FF00", width=3)  # Corda

        # Desenho do boneco conforme os erros (6 vidas iniciais)
        erros = 6 - self.tentativas_restantes

        if erros >= 1:  # Cabeça
            self.canvas_forca.create_oval(120, 50, 160, 90, outline="#00FF00", width=3)
        if erros >= 2:  # Corpo
            self.canvas_forca.create_line(140, 90, 140, 140, fill="#00FF00", width=3)
        if erros >= 3:  # Braço esquerdo
            self.canvas_forca.create_line(140, 105, 110, 120, fill="#00FF00", width=3)
        if erros >= 4:  # Braço direito
            self.canvas_forca.create_line(140, 105, 170, 120, fill="#00FF00", width=3)
        if erros >= 5:  # Perna esquerda
            self.canvas_forca.create_line(140, 140, 115, 175, fill="#00FF00", width=3)
        if erros >= 6:  # Perna direita
            self.canvas_forca.create_line(140, 140, 165, 175, fill="#00FF00", width=3)

    def capturar_teclado(self, event):
        letra = event.char.lower()
        if letra in self.botoes_letras:
            self.processar_tentativa(letra)

    def processar_tentativa(self, letra):
        if self.botoes_letras[letra]['state'] == tk.DISABLED:
            return

        self.botoes_letras[letra].config(state=tk.DISABLED, bg="#112211", fg="#004400")

        if letra in self.palavra_secreta:
            for i, l in enumerate(self.palavra_secreta):
                if l == letra:
                    self.letras_descobertas[i] = letra
            self.label_palavra.config(text=" ".join(self.letras_descobertas))
        else:
            self.tentativas_restantes -= 1
            self.label_tentativas.config(text=f"Tentativas restantes: {self.tentativas_restantes}")
            self.atualizar_desenho_forca()

        self.verificar_fim_de_jogo()

    def dar_dica(self):
        if self.tentativas_restantes <= 1:
            messagebox.showwarning("Dica indisponível",
                                   "Você precisa de pelo menos 2 tentativas restantes para pedir uma dica!")
            return

        letras_restantes = [l for i, l in enumerate(self.palavra_secreta) if self.letras_descobertas[i] == '_']

        if letras_restantes:
            letra_dica = random.choice(letras_restantes)
            self.tentativas_restantes -= 1
            self.label_tentativas.config(text=f"Tentativas restantes: {self.tentativas_restantes}")
            self.atualizar_desenho_forca()
            self.processar_tentativa(letra_dica)

    def verificar_fim_de_jogo(self):
        if '_' not in self.letras_descobertas:
            messagebox.showinfo("Vitória!", f"Parabéns! Você descobriu a palavra:\n\n{self.palavra_secreta.upper()}")
            self.reiniciar_jogo()
        elif self.tentativas_restantes <= 0:
            messagebox.showerror("Game Over", f"Você perdeu!\nA palavra correta era:\n\n{self.palavra_secreta.upper()}")
            self.reiniciar_jogo()


if __name__ == "__main__":
    root = tk.Tk()
    app = JogoForcaGUI(root)
    root.mainloop()