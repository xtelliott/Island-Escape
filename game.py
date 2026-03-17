import characters
import rooms
import item
import random
import json

class Game:
    def __init__(self):
        self.player = None

    def __init__(self, player, playerSkill, inventory, luck, inputRooms):
        # Converting a json file's inventoryList of Item names to Item objects
        newInventory = []
        if inventory != []:
            for newItem in inventory:
                itemName = newItem[0]
                itemDesc = newItem[1]
                inventoryItem = item.Item(itemName, itemDesc)
                newInventory.append(inventoryItem)

        self.player = characters.Player(player, playerSkill, newInventory, luck)
        self.inputRooms = inputRooms
        self.rooms = {}

    def initialize_game(self):
        print("\n<-----Island Adventure----->\n\n"
            "You wake up stranded on a deserted island, unsure of how you got there.\n" 
            "You must search the island for resources as it is your only hope for survival.")
        
        # Preventing games with save files from reprompting the user for character and skill choice
        if self.player.get_name() == "":
            print("\n<-----Select Your Character----->\n")
            self.player.choose_character()

        if self.player.get_skill() == "":
            print("\n<-----Character Skills----->\n")
            self.player.choose_skill()

        # Initializes rooms based on rooms.json data to avoid accessing unavailable rooms
        if "Large Bush" in self.inputRooms:
            self.rooms["Large Bush"] = rooms.Room("Large Bush",
                    ("The leaves are so layered that it is impossible to see inside the bush.\n"
                    "You push through the branches and stumble upon a small hole, giving you a chance to breathe.\n"
                    "Berries now cover the branches and a pile of sticks sits at your feet."),
                    {"A" : "Dig through the pile of sticks",
                    "B" : "Eat the berries",
                    "C" : "Leave the large bush"},
                    {"A" : (("You throw the sticks to the side, hoping to uncover something of use.\n"
                            "A walkie talkie reveals itself, blinking with a low battery charge.\n"
                            "You push the button and ask for help. A man responds, \"Stay where you're at!\""), 
                            ("You throw the sticks to the side, hoping to uncover something of use.\n"
                            "A walkie talkie reveals itself, blinking with a low battery charge.\n"
                            "You push the button and ask for help, but the walkie powers off and nothing is heard.")), 
                    "B" : (("You pick a handful of berries from the branches.\n"
                            "They are super sour but you are so hungry it doesn't matter.\n"
                            "You feel great for a few minutes but then your face starts to swell and your vision goes dark."), 
                            ("You pick a handful of berries from the branches.\n"
                            "They are super sour and you immediately spit them out.")), 
                    "C" : ("You push through the branches until you can see outside again.\n"
                            "A swarm of wasps notices you from afar and moves in your direction.\n"
                            "You escape the wasps after running as hard as you can, but they now inhabit the bush.")},
                    item.Item("Golden Pear", "You eat the pear and it tastes delicious. +1 luck!")
                )
            
        if "Beach" in self.inputRooms:
            self.rooms["Beach"] = rooms.Room("Beach",
                    ("The sand is pushed by the waves and brushes over your feet.\n"
                    "You see a dock in the distance with a single barrel.\n"
                    "Inside the barrel is a large paddle and a metal detector."),
                    {"A" : "Spell out \"S.O.S.\" in the sand",
                    "B" : "Use metal detector",
                    "C" : "Leave the beach"},
                    {"A" : (("You grab the paddle and spend an hour carving massive letters into the sand.\n"
                                        "You wait and wait, are left defeated as nothing happens.\n"
                                        "Finally, a man waves from a plane circling you overhead."), 
                                        ("You grab the paddle and quickly carve the message into the sand.\n"
                                        "You wait for hours, but no one comes.")), 
                                "B" : (("The metal detector beeps as you power it on and run back to the sand.\n"
                                        "For a while you hear nothing, but soon the beeping won't stop.\n"
                                        "You dig furiously under your feet, but become pale once you discover a landmine."), 
                                        ("The metal detector beeps as you power it on and run back to the sand.\n"
                                        "You dig furiously at the first sign of treasure.\n"
                                        "Dissapointment overwhelms you as you pull out a fake gold watch.")), 
                                "C" : ("You follow your footprints from when you arrived on the beach.\n"
                                        "Part of you wants to stay but you know you must find shelter soon.\n"
                                        "It's getting too cold to be outside anyways.")},
                    None
                )
            
        if "Cave" in self.inputRooms:
            self.rooms["Cave"] = rooms.Room("Cave",
                    ("The celilings are jagged and the walls layered with rock and dust.\n"
                    "A torch rests in a mantle up ahead and you head towards it.\n"
                    "The light reveals a deep cavern that interrupts the path. The only way forward is left or right."),
                    {"A" : "Continue down the cave to the right",
                    "B" : "Continue down the cave to the left",
                    "C" : "Leave the cave"},
                    {"A" : (("You venture into the right side of the cave.\n"
                            "A minecart rests on a track in the corner with the words \"TO SURFACE\" carved in the wall.\n"
                            "You take a seat and the track wheels you forward until you reach civilization."), 
                            ("You venture into the right side of the cave.\n"
                            "On the floor lays forgotten mining equipment, but it appears to be a dead end.")), 
                    "B" : (("You venture into the left side of the cave.\n"
                            "The center of the room presents a statue holding a glowing orb.\n"
                            "You grab the orb and the roof of the cave starts to collapse."), 
                            ("You venture into the left side of the cave.\n"
                            "You notice rare minerals on the walls, but not much else.")), 
                    "C" : ("You exit the cave and a vulture circles overhead.\n"
                            "It prepares for a nosedive and you jump as it comes barreling towards you.\n"
                            "It misses, but lifts a rock from the cave roof, toppling the entrance.")},
                    item.Item("Geode", "You crack open the geode and find ancient water stored inside. It tastes awful but you feel more hydrated.")
                )
            
        if "Abandoned Hut" in self.inputRooms:
            self.rooms["Abandoned Hut"] = rooms.Room("Abandoned Hut",
                    ("The compact hut is hit by a gust of wind and sways on its thin stilts.\n"
                                    "You climb the ladder and enter the dark room only to discover a labratory.\n"
                                    "Desks are scattered with tubes and vials hinting of an experiement, and a mysterious green potion lies on the center table."),
                    {"A" : "Drink the mysterious potion",
                    "B" : "Brew your own potion",
                    "C" : "Leave the abandoned hut"},
                    {"A" : (("You cautiously drink the potion, and it actually tastes pretty good.\n"
                            "You start to feel tingly and your vision gets blurry.\n"
                            "You blink and are transported back to your house, safe from the island."), 
                            ("You cautiously drink the potion, and it actually tastes pretty good.\n"
                            "You wait a few minutes but feel nothing. Maybe it was just a smoothie?")), 
                    "B" : (("The opportunity to make an experiment of your own feels exciting and you rush to the nearest vial.\n"
                            "\"A little bit of this, and a touch of that!\" You say, mixing in different solutions.\n"
                            "You notice an odd smell before the vial starts to smoke and explodes in your face."), 
                            ("You sit down at the desk, eager to create something new.\n"
                            "Nothing reacts as you continue to throw in every ingredient you can find.\n"
                            "You give up and just take a sip, immediately spitting it out.")), 
                    "C" : ("You walk down the steps of the abandoned hut.\n"
                            "The wood snaps as you hit the last step, sending you forward.\n"
                            "The hut's foundation collapses in response and sinks into the pond beneath it.")},
                    None
                )
            
        if "Helicopter Wreckage" in self.inputRooms:
            self.rooms["Helicopter Wreckage"] = rooms.Room("Helicopter Wreckage",
                    ("The main propeller lies on the ground, shattered at the center.\n"
                    "A plume of smoke rises from the top indicating a recent crash.\n"
                    "Both the passenger and pilot doors are closed but their locks are missing."),
                    {"A" : "Open the passenger door",
                    "B" : "Open the pilot door",
                    "C" : "Leave the helicopter wreckage"},
                    {"A" : (("You open the passenger door and the seat ejects itself into the air.\n"
                            "A secret compartment sits under where the seat once was.\n"
                            "You open the hatch to find a small screen that flashes \"SIGNAL ACCQUIRED\"."), 
                            ("You open the passenger door but find nothing of use.\n"
                            "The overhead compartment has a pair of sunglasses, maybe you can use those?")), 
                    "B" : (("You open the pilot door and sit in the cockpit.\n"
                            "As you rumage through their belongings the seat clicks underneath you.\n"
                            "You panic realizing you accidentally hit the eject button and are launched straight into the air."), 
                            ("You open the pilot door and sit in the cockpit.\n"
                            "You rumage through their belongings but find nothing.")), 
                    "C" : ("You walk away from wreck, disappointed with your lack of findings.\n"
                            "The engine ignites as you turn away, forcing you to take cover.\n"
                            "You peak out from behind a tree and the only thing left is a pile of ash.")},
                    item.Item("Aviator Sunglasses", "You put on the glasses and instantly feel cooler. +2 luck!")
                )
            
        if "Tunnel" in self.inputRooms:
            self.rooms["Tunnel"] = rooms.Room("Tunnel",
                    ("Gravel crunches under your feet as you make your way into the tunnel.\n"
                    "The only light source remains behind you and it gets harder and harder to see.\n"
                    "You hold your hand against the wall and feel your way towards the exit."),
                    {"A" : "Continue down the tunnel",
                    "B" : "Take a shortcut",
                    "C" : "Leave the tunnel"},
                    {"A" : (("After a long while you reach a glimpse of light.\n"
                            "As you get closer, you begin to hear laughter and music.\n"
                            "You stand in awe as reach civilization. \"Are you okay, buddy?\" A stranger asks."), 
                            ("You walk for hours only to feel like you made no progress.\n"
                            "The only thing you are sure of is that the entrance is behind you.")), 
                    "B" : (("You notice an opening to the left and divert from the main path.\n"
                            "As you step into the opening you quickly realize it has no floor.\n"
                            "You fall until you land in a dark cavern, clueless as to where you are."), 
                            ("You walk until you see a doorway on your left.\n"
                            "You step through and walk in a circle until you are back where you started.")), 
                    "C" : ("You head back towards the entrance and hear a noise above you.\n"
                            "A jaguar rests in a tree, watching your every move.\n"
                            "You slowly back away and sprint towards an alternate exit once you are around the corner.")},
                    None
                )
            
        if "Ancient Temple" in self.inputRooms:
            self.rooms["Ancient Temple"] = rooms.Room("Ancient Temple",
                    ("The cracked walls are littered with carvings and cobwebs hang from the ceiling.\n"
                    "You notice a single lever on the left side of the room.\n"
                    "You also notice a lever on the right side of the room."),
                    {"A" : "Flip the lever on the left side of the room",
                    "B" : "Flip the lever on the right side of the room",
                    "C" : "Leave the ancient temple"},
                    {"A" : (("You flip the lever and the ground starts to shake.\n"
                            "A pit opens in the center of the room and a platform rises in place of the hole.\n"
                            "A helicopter sits on the platform and turns itself on as the celing opens."), 
                            ("You flip the lever yet nothing happens.\n"
                            "You flip it again. Nothing.")), 
                    "B" : (("You flip the lever and the ground starts to shake.\n"
                            "You try to jump out of the way but a trapdoor falls from under your feet.\n"
                            "You fall for hours, it seems you're trapped in a bottomless abyss."), 
                            ("You flip the lever yet nothing happens.\n"
                            "You flip it again. Nothing.")), 
                    "C" : ("You walk out of the entrance and the tiles buckle beneath you.\n"
                            "You jump out of the way as a heavy door slams over the entrance\n"
                            "That was close.")},
                    item.Item("Torch", "Flames dance as you ignite the torch. \"Wow, I can see much better now!\"")
                )
            
        if "Tent" in self.inputRooms:
            self.rooms["Tent"] = rooms.Room("Tent",
                    ("The thin fabric of the tent shakes as you enter the opening.\n"
                    "It is empty, though a lantern sits in the center, fueling a green flame.\n"
                    "A notebook rests on a cot in the corner titled \"Survival Guide.\""),
                    {"A" : "Open the notebook",
                    "B" : "Pick up the lantern",
                    "C" : "Leave the tent"},
                    {"A" : (("You flip through the notebook and find a sticky note on the last page.\n"
                            "It reads \"Emergency cell phone under bed. Dial 1.\"\n"
                            "You find the device and press 1. \"Location recieved. Assitance en route.\" Reads an automated machine."), 
                            ("You hurriedly flip through the notebook but find nothing of importance.\n"
                            "\"So much for a surival guide.\" You say, tossing it across the room.")), 
                    "B" : (("You step towards the lantern and slip on a rock by the entrance.\n"
                            "You crash into the lantern and knock it over, setting the tent ablaze."), 
                            ("You move towards the lantern and grab its cold handle.\n"
                            "You set it on a nightstand by the entrance so you don't forget it on your way out.")), 
                    "C" : ("You exit the tent and zip up the entrance on your way out.\n"
                            "The zipper snaps once it hits the top, preventing you from re-entering.")},
                    None
                )
            
        if "Ocean" in self.inputRooms:
            self.rooms["Ocean"] = rooms.Room("Ocean",
                    ("Waves splash against a wall of rocks on the shore as the sun begins to set.\n"
                    "The water is a dark blue and its freezing temperature shocks your skin.\n" 
                    "\"Why did I come in here?\" You ask yourself."),
                    {"A" : "Dive as far as you can and explore what's beneath you",
                    "B" : "Swim towards the sunset",
                    "C" : "Swim back to the shore"},
                    {"A" : (("You plunge into the dark, cold, depths and stumble upon a sunken ship.\n"
                            "Through broken windows you make your way to the supply closet and discover an unopened pack of flares.\n"
                            "You light them up once you hit the shore and after wading for an hour you are finally rescued."), 
                            ("You wander aimlessly through the water and pass through a cluster of seaweed.\n"
                            "The slimy texture sends chills down your spine and you race back to the surface.")), 
                    "B" : (("You remember your training from first grade swimming lessons and start performing the butterfly technique.\n"
                            "Unfortunately, your loud splashing attracts the attention of a nearby shark who invites his friends to come take a look."), 
                            ("You make your way towards the sunset, searching for nearby land.\n"
                            "There is nothing around you but the shore you came from, and you are losing sunlight fast.")), 
                    "C" : ("You make your way back onto the shore as you shiver from the cold.\n"
                            "You grab a stack of fallen leaves and create a makeshift towel to keep you warm.\n"
                            "\"I'm not going back in there.\" You mumble.")},
                    item.Item("Giant Clam", "The clam is asleep so you open its mouth. Inside is a golden pearl, +3 luck!")
                )
            
        if "Treehouse" in self.inputRooms:
            self.rooms["Treehouse"] = rooms.Room("Treehouse",
                    ("The ladder falls as you ascend the last step to the creaky treehouse.\n"
                    "The room is compact and littered with trash.\n" 
                    "A desk sits facing the door with an radio and a coffee pot."),
                    {"A" : "Use the radio", 
                    "B" : "Take a sip of coffee", 
                    "C" : "Leave the treehouse"},
                    {"A" : (("The radio crackles alive as you twist the power switch. \"Hello? Can anyone hear me?\" you say.\n"
                            "\"Found 'em!\" a man exclaims to his team over the speaker. \"We're on our way!\""),
                            ("The radio crackles alive as you twist the power switch. \n"
                            "You press down the button and it immediately shuts off. \"Dang it.\"")),
                    "B" : (("You reach for the coffee pot, but stumble into the desk and knock it over.\n"
                            "Coffee drowns the radio, as sparks emit from it.\n"
                            "Unfortunately that was your only contact. You were not rescued."),
                            ("You take a sip of coffee and immediately spit it out.\n"
                            "Who knows how long that's been in there...")),
                    "C" : ("You have no choice but to jump down from the treehouse.\n"
                            "You aim for a nearby bush and brace for impact as you leap.\n"
                            "You hit the cold dirt and sprain your ankle, but at least you're on the ground again.")},
                    None
                )

    def display_rooms(self):
        print("\n<-----Rooms----->\n")
        for room in self.rooms:
            print("- " + room)
        roomChoice = input("\nEnter the room you wish to explore: ")
        roomChoice = roomChoice.title()

        while(roomChoice not in self.rooms):
            roomChoice = input("\nPlease enter a valid room: ")
            roomChoice = roomChoice.title()

        return roomChoice

    def display_choices(self, roomChoice, removeChoiceA):
        print("\n<-----Description----->\n\n" + self.rooms[roomChoice].get_description() + "\n")

        print("<-----Choices----->\n")
        for choice in self.rooms[roomChoice].choices:
            print(choice + ". " + self.rooms[roomChoice].get_choice(choice))

        validChoices = ["A", "B", "C"]

        # If A has already been chosen remove it from validChoices and input prompts
        if removeChoiceA:
            actionInput = input("\nEnter your choice (B or C): ")
            actionInput = actionInput.capitalize()
            validChoices.remove("A")
            while (actionInput not in validChoices):
                actionInput = input("\nPlease enter a valid choice (B or C): ")
                actionInput = actionInput.capitalize()
        
        else:
            actionInput = input("\nEnter your choice (A, B, or C): ")
            actionInput = actionInput.capitalize()
            while (actionInput not in validChoices):
                actionInput = input("\nPlease enter a valid choice (A, B, or C): ")
                actionInput = actionInput.capitalize()

        return actionInput
    
    def spawn_enemy(self):
        print("\n<-----Bear Attack----->")
        print(("\nYou hear a branch snap behind you and freeze suddenly.\n" 
              "Turning slowly, you realize a grizzly bear has been trailing you since you woke up.")) 
        
        if (self.player.get_name() == "Stegosaurus"):
            print("\n<-----Stegosaurus Wins!----->")
            print("\nYour new dinosaur instincts take over and you roar as loud as you can\n"
                  "The bear frowns and runs away in fear.")
            input("\nEnter any key to continue: ")
            return False
            
        options = ["Trick", "Feed", "Fight", "Defend"]

        print("\n<-----Options----->\n")
        for option in options:
            print("- " + option)
        reaction = input("\nChoose wisely: ")
        reaction = reaction.capitalize()

        while (reaction not in options):
            reaction = input("\nPlease enter a valid response (Trick, Feed, Fight, or Defend): ")
            reaction = reaction.capitalize()

        print()
        enemyDefeated = True

        match(self.player.get_name()):
            case "Magician" :
                if (reaction == "Trick"):
                    print(("You take off your top hat and magically pull out a rabbit.\n"
                          "You toss it to the side and the bear falls for your distraction.\n"
                          "It takes the bear a while to realize you threw it a stuffed animal, but you are long gone regardless."))
                else:
                    enemyDefeated = False
            case "Chef" :
                if (reaction == "Feed"):
                    print(("Using every ingredient you have found on your journey, you put together a fancy steak dinner.\n"
                          "The bear seems pleased and walks over to try the dish.\n"
                          "It is so enthused by your cooking that it allows you to leave."))
                else:
                    enemyDefeated = False
            case "Wrestler" :
                if (reaction == "Fight"):
                    print(("You lunge toward the bear and catch it off guard.\n"
                          "A moment later you've got it in an unbreakable hold and it struggles to get free.\n"
                          "The bear eventually stops resisting and you let go as it sprints away."))
                else:
                    enemyDefeated = False
            case "Architect" : 
                if (reaction == "Defend"):
                    print(("You scan the environment for any materials and reach for a nearby log.\n"
                          "In the blink of an eye, you surround yourself in walls layered with stones and branches.\n"
                          "The bear is confused as its attacks are unable to break the structure, and it walks away."))
                else:
                    enemyDefeated = False
 
        if (not enemyDefeated):
            if (reaction == "Defend"):
                reaction = "defend against"
            print(("I should " + reaction.lower() + " the bear! You think.\n"
                  "You take a step back but the bear appears to be one step ahead of you.\n"
                  "It lunges towards you and wins the battle. Better luck next time.\n"))
            return True
                
        input("\nEnter any key to continue: ")
        return False
    
    def spawn_treasure(self):
        if (self.player.get_name() != "Stegosaurus" and random.randint(0, 1) == 1):
            treasure = item.Item("Magic Mirror", ("You look in the mirror and your reflection is consumed by a cloud of smoke.\n"
                                                  "In the blink of an eye, you transform into a Stegosaurus."))
        else:
            treasure = item.Item("Cursed Artifact", ("You take out the artifact and it begins to glow.\n"
                                                     "All of your items have suddenly disappeared..."))

        if (treasure not in self.player.get_inventory()):
            print("\n<-----Treasure Found!----->")
            print("\nYou stumble on a rock buried in the ground as you take a step forward. Wait that wasn't a rock!")
            self.player.add_to_inventory(treasure)
            input("\nEnter any key to continue: ")


    def start_game(self):
        keepPlaying = 'Y'
        resetSave = 'N'
        allRooms = ["Large Bush", "Beach", "Cave", "Abandonded Hut", "Helicopter Wreckage", "Tunnel", "Ancient Temple", "Tent", "Ocean", "Treehouse"]
        
        while (keepPlaying == 'Y' or keepPlaying == 'y'):

            if resetSave == 'Y' or resetSave == 'y':
                self = Game("", "", [], 0, allRooms)

            self.initialize_game()
            roomInput = self.display_rooms()
            gameOver = False
            dontPrintA = False
            enemySpawned = False
            treasureSpawned = False

            while (not gameOver):

                actionInput = self.display_choices(roomInput, dontPrintA)
                
                # Every "A" choice will have a 33% chance of letting the player win
                # and every "B" choice will have a 25% chance of making the player lose
                if (actionInput == "A" or actionInput == "B"):
                    match(self.player.get_skill()):
                        case "Intelligence" :
                            eventChance = 1
                        case "Strength" :
                            eventChance = 2
                        case "Mobility" :
                            eventChance = 3
                        case "Charisma" :
                            if (actionInput == "A"):
                                eventChance = 1
                            else:
                                eventChance = 4

                    # The higher a player's luck is from using items, the more times they can reroll the random skill checks
                    tempLuck = self.player.get_luck()
                    randomChance_a = random.randint(0, 2)
                    randomChance_b = random.randint(0, 3)
                    while (tempLuck > 0):
                        randA = random.randint(0, 2)
                        if (randA == eventChance):
                            randomChance_a = randA
                        randB = random.randint(0, 3)
                        if (randB != eventChance):
                            randomChance_b = randB
                        tempLuck -= 1


                    # ...[actionInput][0] prints game over result while ...[actionInput][1] prints dialogue to continue
                    if ((actionInput == "A" and len(self.rooms) == 1) or
                        # The player should automatically win with the last room if they still haven't won after going through all other rooms
                        (actionInput == "A" and eventChance == randomChance_a)):
                        print("\n" + self.rooms[roomInput].get_result(actionInput)[0] + "\n")
                        gameOver = True
                        print("Congratulations, you won the adventure!\n")
                        # If the player wins in this room, the save file should remove it as an option for new games
                        self.rooms.pop(roomInput)

                    elif (actionInput == "B" and eventChance == randomChance_b):
                        print("\n" + self.rooms[roomInput].get_result(actionInput)[0] + "\n")
                        gameOver = True
                        print("Sorry, you lost the adventure.\n")

                    else:
                        # Want to avoid cluttering the screen for player's readability
                        print("\n" + self.rooms[roomInput].get_result(actionInput)[1])
                        # If the player did not win from choice A, remove A from the choices so they explore other rooms
                        if (actionInput == "A"):
                            self.rooms[roomInput].choices.pop(actionInput)
                            dontPrintA = True

                             # A room's item will be added if the room has one and the choice is A
                            if (self.rooms[roomInput].room_item):
                                self.player.add_to_inventory(self.rooms[roomInput].room_item)

                        openInventory = input("\nEnter I to open your inventory or C to continue: ")
                        if (openInventory == "I" or openInventory == "i"):
                            self.player.list_inventory()

                # Every "C" choice will go back to the rooms menu
                elif (actionInput == "C"):
                    print("\n" + self.rooms[roomInput].get_result(actionInput))

                    openInventory = input("\nEnter I to open your inventory or C to continue: ")
                    if (openInventory == "I" or openInventory == "i"):
                        self.player.list_inventory()

                    # Once a room has been left it cannot be re-entered
                    self.rooms.pop(roomInput)
                    roomInput = self.display_rooms()
                    dontPrintA = False

                # As long as the game is not over, an enemy encounter may randomly spawn
                if (not enemySpawned and not gameOver and random.randint(1, 5) == 3):
                    gameOver = self.spawn_enemy()
                    enemySpawned = True

                # 1/4 chance for a treasure to spawn
                if (not treasureSpawned and not gameOver and random.randint(1, 4) == 3):
                    self.spawn_treasure()
                    treasureSpawned = True
            
            keepPlaying = input("Would you like to play again? (Y/N): ")
            resetSave = input("Would you like to reset your save file? (Y/N): ")
                    

        with open("rooms.json", 'w') as outfile:
            roomsList = []
            # Reset rooms.json if the player has run out of rooms
            if len(self.rooms) == 1 or resetSave == 'Y' or resetSave == 'y':
                roomsList = allRooms

            for room in self.rooms:
                roomsList.append(room)
            json.dump(roomsList, outfile)
    
        with open("players.json", "w") as outfile:

            # Because json.dump does not accept the Item object, convert the inventory's items into a list with just their names
            inventoryList = []
            for item in self.player.get_inventory():
                inventoryList.append((item.name, item.outcome))
                
            if resetSave == "Y" or resetSave == "y":
                playerData = {"player" : "", "skill" : "", "inventory" : [], "luck" : 0}
            else:
                playerData = {
                    "player" : self.player.get_name(),
                    "skill" : self.player.get_skill(),
                    "inventory" : inventoryList,
                    "luck" : self.player.get_luck()
                }
            
            json.dump(playerData, outfile)