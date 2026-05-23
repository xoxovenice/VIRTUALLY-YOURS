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
    "A ruckus nearby stopped me from walking."
    "Well, if it's a fight, I think it'd be fun to listen to-"
    w1 "You kidding!?" with vpunch
    w1 "It's been two weeks and you still don't have any money!?"
    iyo "I said I'm sorry-!"
    w2 "You'll be real sorry when I shove my foot up your ass!"
    w1 "Woah woah, too far man."
    w2 "Sorry man."
    w1 "All good."
    w1 "Yeah, I'll make you real sorry when I shove my foot up your ass!"
    iyo "That's exactly what the other guy said!"
    w3 "You talking back, bro?"
    "Where'd that guy even come from???"
    iyo "No, I'm sorry..."
    w1 "Dude you're late again!"
    w3 "No I'm not, you guys said during lunch?"
    w2 "Lunch started 2 minutes ago!"
    w3 "That's only two minutes late!"
    w1 "Yeah but we gotta find this guy-"
    "The first bully points at the victim, who just smiled and waved."
    w1 "Which usually takes like an extra 5 minutes!"
    iyo "It takes 4.5 minutes actually, our classrooms are that walking distance."
    w1 "Thanks, Theodore."
    $ iyo.name = "Theodore"
    iyo "Happy to help."
    w2 "Dude, look! Even he's much more cooperative!"
    w3 "What, like I'm not???"
    w1 "You ARE, you're just always late!"
    "Okay, these guys seem pretty distracted. I should probably help the victim."
    "Should I help him or...?"
    menu:
        "Help him out":
            $ iyo.heart += 80
            "I have a feeling this might change my life."
            "I looked at him and luckily, he noticed. Blinking at me before I whisper-yelled at him:"
            pov "Pssst! Hey!"
            "I moved slowly towards him, lending my hand out which he took eagerly."
            "His grip is so strong!? Why doesn't he fight back then!?" with vpunch