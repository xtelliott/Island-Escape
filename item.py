class Item:
    def __init__(self, name, outcome):
        self.name = name
        self.outcome = outcome

    def get_name(self):
        return self.name

    def use_item(self, luck, name, inventory):
        print("\n" + self.outcome)

        match(self.name):
            case "Golden Pear" : 
                # Luck should be limited to a max of 3 when stacking item buffs
                if (luck <= 2):
                    luck += 1
            case "Aviator Sunglasses" :
                if (luck <= 1):
                    luck += 2
                elif (luck < 3):
                    luck += 1
            case "Giant Clam" : 
                if (luck == 0):
                    luck += 3
                elif (luck < 3):
                    luck += 1
            case "Magic Mirror" :
                name = "Stegosaurus"
            case "Cursed Artifact" :
                # Removing all items besides the newly accquired artifact
                inventory = ["Cursed Artifact"]

        return luck, name, inventory
