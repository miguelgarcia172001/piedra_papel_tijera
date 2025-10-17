import random

def validate_move(move):
    """
    Valida que la jugada del jugador sea 'piedra', 'papel' o 'tijera'.
    Devuelve la jugada en minúsculas si es válida, o None si es inválida.
    """
    move = move.lower()
    if move in ["piedra", "papel", "tijera"]:
        return move
    return None

def random_move():
    """
    Genera una jugada aleatoria para la computadora.
    """
    return random.choice(["piedra", "papel", "tijera"])

def determine_winner(player, computer):
    """
    Determina el ganador entre la jugada del jugador y la de la computadora.
    Devuelve:
        - 'jugador' si gana el jugador
        - 'computadora' si gana la computadora
        - 'empate' si hay empate
    """
    if player == computer:
        return "empate"
    elif (player == "piedra" and computer == "tijera") or \
         (player == "papel" and computer == "piedra") or \
         (player == "tijera" and computer == "papel"):
        return "jugador"
    else:
        return "computadora"
