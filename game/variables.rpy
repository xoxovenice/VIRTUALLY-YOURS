init python:

    class IyoState:
        def __init__(self):
            self.met = False
            self.name = "???"

            self.heart = 0
            self.anger = 0
            self.hate = 0
            self.stalking = False
            self.caught = False

    class PlayerState:
        def __init__ (self):

            self.health = 100
            self.sanity = 100
            self.drugged = 0
            self.bonding = 0
            self.insecure = 0
            self.lunch = None

            self.pov = {
                "meek": 0,
                "pos": 0,
                "blunt": 0,
                "rude": 0,
                "quiet": 0,
                "loud": 0,
                "srs": 0
            }

            self.give_name = False
    
    class WorldState:
        def __init__ (self):
            self.pop = 50

    iyo = IyoState()
    player = PlayerState()
    world = WorldState()