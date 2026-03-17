class Player:
    def __init__(self, name, skill, inventory, luck):
        self.name = name
        self.inventory = inventory
        self.skill = skill
        self.luck = luck

    def get_name(self):
        return self.name
    
    def get_inventory(self):
        return self.inventory
    
    def get_skill(self):
        return self.skill
    
    def get_luck(self):
        return self.luck

    def choose_character(self):
        characters = ["Magician", "Chef", "Wrestler", "Architect"]
        for i in range(4):
            print("- " + characters[i])
        self.name = input("\nEnter the character you wish to play as: ")
        self.name = self.name.capitalize()
        while (self.name not in characters):
            self.name = input("\nPlease select a valid character: ")
            self.name = self.name.capitalize()

    def choose_skill(self):
        # Each skill is later assigned a number and tested against a random variable.
        skills = ["Intelligence", "Strength", "Mobility", "Charisma"]
        for i in range(4):
            print("- " + skills[i])

        self.skill = input("\nEnter the skill you wish your character to be proficient in: ")
        self.skill = self.skill.capitalize()
        while (self.skill not in skills):
            self.skill = input("\nPlease select a valid skill: ")
            self.skill = self.skill.capitalize()

    def add_to_inventory(self, item):
        if (item.name not in self.inventory):
            print("\nItem added to inventory! - " + item.name)
            self.inventory.append(item)

    def remove_from_inventory(self, item):
        self.inventory.remove(item)

    def list_inventory(self):
        if (len(self.inventory) == 0):
            print("\n<-----Inventory----->\n")
            print("Empty")
        else:
            itemChoice = ""
            while self.inventory != [] and itemChoice != "I" and itemChoice != "i":
                print("\n<-----Inventory----->\n")
                for item in self.inventory:
                    print("- " + item.name)

                itemChoice = input("\nEnter the item you would like to use or I to exit your inventory: ")
                itemChoice = itemChoice.title()

                if itemChoice != "I" and itemChoice != "i":
                    itemNames = []
                    for item in self.inventory:
                        itemNames.append(item.get_name())
                    
                    while itemChoice not in itemNames:
                        itemChoice = input("\nPlease select a valid item: ")
                        itemChoice = itemChoice.title()

                    i = itemNames.index(itemChoice)
                    self.luck, self.name, self.inventory = self.inventory[i].use_item(self.luck, self.name, self.inventory)
                    self.remove_from_inventory(self.inventory[i])
                
        input("\nEnter any key to continue: ")