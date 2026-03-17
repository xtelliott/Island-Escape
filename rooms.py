class Room:
    def __init__(self, name, description, choices, results, room_item):
        self.name = name
        self.description = description
        self.choices = choices
        self.results = results
        self.room_item = room_item

    def get_description(self):
        return self.description

    def get_choice(self, choiceLetter):
        return self.choices[choiceLetter]
    
    def get_result(self, resultLetter):
        return self.results[resultLetter]