import game
import json

if __name__ == "__main__":
    try:
        with open("rooms.json", "r") as rooms:
            roomSave = json.load(rooms)
            with open("players.json", "r") as players:
                gameSave = json.load(players)
                newGame = game.Game(gameSave["player"], gameSave["skill"], gameSave["inventory"], gameSave["luck"], roomSave)
                newGame.start_game()
                players.close()
            rooms.close()
    except FileNotFoundError:
            print("Error: File not found")