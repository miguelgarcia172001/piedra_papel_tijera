import game

def main():
    print("=== Juego: Piedra, Papel o Tijera ===")

    ganadas = 0
    perdidas = 0
    empatadas = 0
    total_partidas = 0

    while True:
        player_move = input("\nElige tu jugada (piedra, papel, tijera) o 'salir' para terminar: ").lower()

        if player_move == "salir":
            print("\n👋 Gracias por jugar, ¡hasta la próxima!")
            print(f"Resumen final: Jugaste {total_partidas} partidas.")
            print(f"Ganaste: {ganadas}, Perdiste: {perdidas}, Empataste: {empatadas}")
            break

        player_move = game.validate_move(player_move)
        if not player_move:
            print("⚠️ Jugada inválida. Por favor elige: piedra, papel o tijera.")
            continue

        computer_move = game.random_move()
        print(f"🤖 La computadora eligió: {computer_move}")

        result = game.determine_winner(player_move, computer_move)
        total_partidas += 1

        if result == "jugador":
            print("🎉 ¡Ganaste esta partida!")
            ganadas += 1
        elif result == "computadora":
            print("💻 La computadora ganó esta partida.")
            perdidas += 1
        else:
            print("🤝 ¡Esta partida fue un empate!")
            empatadas += 1

        # Mostrar el resumen parcial después de cada partida
        print(f"\n📊 Estadísticas hasta ahora:")
        print(f" - Partidas jugadas: {total_partidas}")
        print(f" - Ganadas: {ganadas}")
        print(f" - Perdidas: {perdidas}")
        print(f" - Empatadas: {empatadas}")

        # Preguntar si quiere seguir jugando
        seguir = input("\n¿Quieres jugar otra partida? (s/n): ").lower()
        if seguir != 's':
            print("\n👋 Gracias por jugar, ¡hasta la próxima!")
            print(f"Resumen final: Jugaste {total_partidas} partidas.")
            print(f"Ganaste: {ganadas}, Perdiste: {perdidas}, Empataste: {empatadas}")
            break

if __name__ == "__main__":
    main()
