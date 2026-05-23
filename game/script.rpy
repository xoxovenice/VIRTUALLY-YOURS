label start:
    "I've never had an ''interesting'' life,"
    "I've had friends, yeah, sure. Some stayed, some went, some I talk to every other full moon but-"
    "Nothing completely out of the ordinary, you know?"
    "Nothing... Aside from..."
    scene iyoinph with dissolve
    "Him."
    "He's obviously crazy if you couldn't tell."
    "But he's been physically harmless."
    "Mentally? The answer's pretty obvious, right?"
    scene black with fade
    "I've never ''properly'' met him, in fact, I barely talked to him."
    "Even then, my last conversation with him was about... Maybe the last year of highschool?"
    with fade
    "It was in class, I was zoned out and lunch almost nearby. Class was boring aside from the two idiots talking to eachother."
    "However, my eyes were focused on my school ID, looking at the name below my portrait."
    $ povname = renpy.input ("What does the ID name say?", length=32)
    $ povname = povname.strip()
    $ povname = povname.title()
    "My name is-"
    
    with vpunch
    f3 "[povname]? You good?"
    pov "Huh? Oh, yeah, just zoned out is all. Was thinking of the future."
    f2 "Really? I didn't know they do that."
    f1 "That's because you don't know anything, dumbass."
    f2 "WOI! Watch your language!"
    "Those two are fighting again... Not really fighting but Cali always seems to get Ian ''provoked'' even if they aren't actually angry with eachother."
    "Okal grinned, staring at her brother and the friend they're ''arguing with''. She leaned closer, voice as low as a whisper:"
    f3 "Lovebirds, amirite?"
    "Ian immediately heard, he always did when it came to his sister teasing them."
    f2 "Waitwaitwaitwaitwait- Hollup- That's not true!"
    "However, Cali went quiet and didn't say a word. Staring at the back of Ian's head."
    "Then, she let out a laugh; smiling and covering her face."
    f1 "HAH!!! As if!"
    pov "... Wait, isn't it already lunch? Why are we still in the classroom?"
    f1 "Oh yeah! You're right! I'm hungry, let's go!"
    "She pushed Ian out of the classroom , who ended up just letting her. Okal looked back at me who joined the other two after I nodded."
    "As I went through my bag, I grabbed..."
    menu:
        "My lunch":
            menu:
                    "I always have homemade lunch":
                        $ player.lunch = "homemadeall"
                        "I always ate something I made from home."
                        "It just feels different."
                    "I sometimes have homemade lunch":
                        $ player.lunch = "homemadesome"
                        "I sometimes buy, I sometimes make my own."
                        "Or I just take from my friends."
                        "{i}(They totally let me tho){/i}"
                        f2 "{size=*0.5}{i}Are we sure about that?{/i}"
                        "Damn, what was that?"
                        "Must've been a nerd outside..."
                    "I rarely have homemade lunch":
                        $ player.lunch = "homemaderare"
                        "I didn't feel like buying from the cafeteria today."
                        "The lines get way too long at days like these, I'll spend more time being around randos than being around my friends."
                        "... My... Weirdo friends..."
                    "This is my first time":
                        $ player.lunch = "homemadevirgin"
                        "This is my first time making my own food for school, actually."
                        "I usually bought something from the cafeteria."
                        "But... I don't feel like taking chances if the food was good today or not."
        "My money":
            menu:
                "I always buy my lunch":
                    $ player.lunch = "buyall"
                    "I don't make my meals, I prefer the school's snacks."
                    "Or I just usually never have the time to make my own meals."
                "I sometimes buy my lunch":
                    $ player.lunch = "buysome"
                    "I sometimes buy, I sometimes make my own."
                    "Or I just take from my friends."
                    "{i}(They totally let me tho){/i}"
                    f1 "{size=*0.5}{i}No, I do not! You have more money than I do and you still take my food!{/i}" with vpunch
                    "Damn, what was that?"
                    "Must've been a fight outside."
                "I rarely buy my lunch":
                    $ player.lunch = "buyrare"
                    "I'm used to homemade meals, so I barely buy fom the cafeteria."
                "This is my first time":
                    $ player.lunch = "buyvirgin"
                    "I have never bought from the cafeteria."
                    "Constant mixed reviews but during mondays I hear it's pretty good."
        "My entire bag":
            "..."
            "Dude did you get stolen from before cus you don't have to take the entire thing with you"
            "I mean valid reaction but is it that serious"
            menu:
                "It IS that serious":
                    $ player.pov["srs"] += 1
                    "Damn"
                    "That's crazy yo"
                "No not really man":
                    $ player.pov["blunt"] += 1
                    "Oh ok"
                "lol no":
                    $ player.pov["pos"] += 1
                    "Goofy ass MC"
                    "Rarely see those these days"
                    pov "What"
                    "Nothing, carry on sorry"
                    pov "???"
        
label iyofirstmeet:
    "I left the classroom, heading to the cafeteria where the three usually were."