
from board import Board
from ships import DEFAULT_SHIPS
import random

def parse_coord(s):
    s = s.strip().upper()
    if len(s) < 2: return None
    row_char = s[0]
    if not ('A' <= row_char <= 'J'): return None
    try:
        col = int(s[1:]) - 1
    except:
        return None
    row = ord(row_char) - ord('A')
    if 0 <= row < 10 and 0 <= col < 10:
        return (row, col)
    return None

def random_move(available):
    return random.choice(list(available))

def game_loop():
    print("=== Batalha Naval ===")
    player = Board("Você")
    cpu = Board("CPU")

    # auto-setup both boards
    player.auto_place_ships(DEFAULT_SHIPS)
    cpu.auto_place_ships(DEFAULT_SHIPS)

    # sets to keep available moves
    player_moves = {(r,c) for r in range(10) for c in range(10)}
    cpu_moves = {(r,c) for r in range(10) for c in range(10)}

    turn = 0  # 0 player, 1 cpu

    while True:
        print("\nSeu tabuleiro (S = seu navio, X = afundado, O = acertos):")
        player.print_public(show_ships=True)
        print("\nTabuleiro inimigo (apenas acertos/erros):")
        cpu.print_public(show_ships=False)

        # Check win conditions
        if cpu.all_sunk():
            print("\nParabéns! Você afundou todos os navios inimigos. Você venceu!")
            break
        if player.all_sunk():
            print("\nSeus navios foram todos afundados. Você perdeu.")
            break

        if turn == 0:
            # player's turn
            valid = False
            while not valid:
                usr = input("\nDigite coordenada para atacar (ex: A5) ou 'q' para sair: ").strip()
                if usr.lower() == 'q':
                    print("Saindo do jogo.")
                    return
                coord = parse_coord(usr)
                if coord is None:
                    print("Formato inválido. Use A1 até J10.")
                    continue
                if coord not in player_moves:
                    print("Você já atacou essa posição. Escolha outra.")
                    continue
                valid = True

            r,c = coord
            player_moves.remove(coord)
            result, ship = cpu.receive_shot(r, c)
            if result == "miss":
                print("ÁGUA.")
                turn = 1
            elif result == "hit":
                print("ACERTO!")
            elif result == "sunk":
                print(f"AFUNDADO! Você afundou o {ship}.")
        else:
            # cpu's turn (random)
            r,c = random_move(cpu_moves)
            cpu_moves.remove((r,c))
            print(f"\nCPU ataca em {chr(ord('A')+r)}{c+1} ...", end=' ')
            result, ship = player.receive_shot(r,c)
            if result == "miss":
                print("ÁGUA.")
                turn = 0
            elif result == "hit":
                print("ACERTOU!")
            elif result == "sunk":
                print(f"AFUNDOU o seu {ship}!")

    print("\nJogo terminado.")
    print("Resumo final — seu tabuleiro:")
    player.print_public(show_ships=True)
    print("\nTabuleiro CPU (com navios):")
    cpu.print_public(show_ships=True)

if __name__ == "__main__":
    game_loop()
