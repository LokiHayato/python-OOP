from models.restaurante import Restaurante

restaurante_mexicano = Restaurante('el nacho', 'Mexicano')
restaurante_mexicano.receber_avaliacao('Gui', 5)
restaurante_mexicano.receber_avaliacao('Laís', 2)
restaurante_mexicano.receber_avaliacao('Emy', 3)


def main():
    Restaurante.listar_restaurantes()

if __name__ == '__main__':
    main()