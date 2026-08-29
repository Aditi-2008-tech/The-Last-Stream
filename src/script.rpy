# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define p = Character("You")
define c = Character("Chat")
define o = Character("Cashier (off-screen)")
define s = Character("Cashier")

default chat_messages = []
default viewers = 5000
default chat_malice = 0
default buy_drink = False

default donation_visible = False
default donation_name = ""
default donation_amount = ""
default donation_message = ""

label news_report_bad:
    scene black
    with fade
    pause 1.0
    show text "The next morning..." at truecenter
    with dissolve 
    pause 2.0

    hide text
    with dissolve

    show text "LOCAL STREAMER REPORTED MISSING\nDURING LATE-NIGHT LIVESTREAM" at truecenter
    with dissolve
    pause 3.5

    hide text
    with dissolve

    show text "Police are investigating the disappearance of a local content creator whose livestream abruptly at 2:17 AM." at truecenter
    with dissolve
    pause 3.5

    hide text 
    with dissolve

    show text "Authorities have asked anyone with information to come forward." at truecenter
    with dissolve

    pause 3.0

    hide text
    with dissolve 

    return



label news_report_good:
    scene black
    with fade
    pause 1.0
    show text "The next morning..." at truecenter
    with dissolve 
    pause 2.0

    hide text
    with dissolve

    show text "LOCAL STREAMER ESCAPES LATE-NIGHT STALKER" at truecenter
    with dissolve
    pause 3.5

    hide text
    with dissolve

    show text "Police arrested a suspected stalker with a weapon early this morning after\n a streamer reported being followed while returning home from a convenience store." at truecenter
    with dissolve
    pause 2.0

    hide text 
    with dissolve

    show text "SUSPECT ARRESTED" at truecenter
    with dissolve

    pause 3.0

    hide text
    with dissolve 

    return

label show_credits:
    scene black
    with fade

    pause 1.0
    show screen ending_credits
    with dissolve

    pause

    return


label show_ending(end_type, end_title, dev_tag):
    scene black
    with fade

    pause 1.0

    show screen end_screen(end_type, end_title, dev_tag)
    with dissolve
    #$ renpy.pause(hard=True)
    pause 3.5

    hide screen end_screen
    with dissolve

    pause 1.0

    show text "{size=28}Thanks for watching.{/size}":
        xalign 0.5
        yalign 0.5
    with dissolve 

    pause 2.5

    hide text
    with dissolve

    pause 1.0

    call show_credits from _call_show_credits

    return

init python:
    renpy.music.register_channel("ambience", mixer="music", loop=True)

#init python:
    #chat_log = ["Hello!", "Welcome to the stream."]


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    

    scene stream_setup
    with fade


    play music "audio/sad_relaxing_lo_fi_melody_loop.ogg" fadein 2.0

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    #show 

    # These display lines of dialogue.

    #relaxed lofi / chilling gaming music

    p "Man... The boss fight was really tough. I'm starving."
    
    p "My stomach has been growling for the last hour."
    
    p "Let me check the cabinets..." 

    scene black
    with fade

    play sound "audio/draweropeningandclosing.ogg"
    $ renpy.pause(8.0, hard=True)
    
    p "Empty. Just crumbs and old energy drink cans."

    scene stream_setup
    with fade

    $ current_menu_caption = "WHAT SHOULD I DO?"

    menu:

        "Take the risk and do a Live IRL Stream to the store":
            jump go_outside

        "Stay home and push through the hunger":
            jump good_ending1

label good_ending1:

    $ viewers -= 40
    
    p "Nah, it's too freezing outside. I'll just drink water and keep gaming"

    call show_ending("Good End", "ENDING (1/7): HOME SWEET HOME", "...Seriously? Why finish the game before it even starts?") from _call_show_ending
    

    return

label go_outside:

    stop music fadeout 2.0

    scene black
    with fade

    play sound "audio/door_opening_and_closing_7.ogg"
    $ renpy.pause(6.0, hard=True)

    "LIVE STREAM STARTING..."

    pause 2.5

    scene street
    with fade

    show screen livestream_status

    play music "audio/ambience_suburban_night_distant_traffic_air_some_light_movement.ogg"

    $ viewers += 300

    p "Alright guys, we are live on mobile! Let's grab some snacks from the nearby convenience store"

    jump act2

label act2:

    scene street
    
    p "Woah! The atmosphere is even more chilling than I thought."

    p "Maybe because I don't go out of my room often."

    play sound "audio/footsteps_ongravel.ogg" fadeout 2.0
    $ renpy.pause(8.0, hard=True)

    p "Still with me, chat?"

    show screen livestream_chat(chat_messages)

    $ chat_messages.append("PixelPanda: it's REALLY quiet")
    pause 1.2
    $ chat_messages.append("Doomplayer7: Loud and clear!")
    pause 1.2
    $ chat_messages.append("ramen09: Night streams hit different.")
    pause 1.2
    $ chat_messages.append("9ukiyo: This feels oddly relaxing")
    pause 1.5
    $ chat_messages.append("MochiToast: pretty empty out there")
    pause 1
    $ chat_messages.append("ToastLord: why is it so dark 😂")
    pause 1
    $ chat_messages.append("VoidWalker: how much farther?")
    pause 1
    $ chat_messages.append("SodaPop: bro is completely alone out there")
    pause 1
    $ chat_messages.append("GhostedUser: lol")


    play sound "audio/egomassive__rustle.ogg"
    $ renpy.pause(2.0, hard=True)

    p "...Did you guys hear that?"

    
    pause 1
    $ chat_messages.append("Ghosthunter99: 👀")
    pause 1
    $ chat_messages.append("PixelPanda: did something move?")
    pause 1
    $ chat_messages.append("Caffeinated: must be the wind💨")
    pause 1
    $ chat_messages.append("VoidWalker: black SUV")
    pause 1.2
    $ chat_messages.append("theKid7: Wind maybe?")
    pause 1.2
    $ chat_messages.append("1flo4: Check the SUV.")
    pause 1.2
    $ chat_messages.append("raraeae01: Someone's standing near the black SUV.")
    pause 2.5
    $ chat_messages.append("ramen09: 😮😮")
    pause 1
    $ chat_messages.append("SleepyFox: probably nothing")

    p "...Standing where?"
    "You squint."
    p "I don't see anybody."

    $ chat_messages.append("theKid7: I don't see anything either.")
    pause 1.2
    $ chat_messages.append("9ukiyo: Left side of SUV.")
    pause 1.2
    $ chat_messages.append("ramen09: Ignore it. Mission first. Snacks >>> Ghosts.")
    pause 1.2

    $ donation_name = "ano999kr"
    $ donation_amount = "100"
    $ donation_message = "Go check the SUV!"
    $ donation_visible = True
    show screen donation_popup
    play sound "audio/notification_chime.ogg"
    pause 4
    hide screen donation_popup
    $ donation_visible = False

    p "A hundred just to investigate a parked car?"

    $ chat_messages.append("Caffeinated: don't investigate random cars")
    $ chat_messages.append("at midnight 💀")
    pause 0.5
    $ chat_messages.append("PxlKnight: mission objective: FOOD")
    pause 1
    $ chat_messages.append("Mango.exe: bro please just go to the store")

    $ donation_name = "theuke02"
    $ donation_amount = "350"
    $ donation_message = "Content! Go Investigate!"
    $ donation_visible = True
    show screen donation_popup
    play sound "audio/notification_chime.ogg"
    pause 4
    hide screen donation_popup
    $ donation_visible = False

    $ donation_name = "tacostacos"
    $ donation_amount = "150"
    $ donation_message = "Ignore it and get the snacks!"
    $ donation_visible = True
    show screen donation_popup
    play sound "audio/notification_chime.ogg"
    pause 4
    hide screen donation_popup
    $ donation_visible = False

    $ donation_name = "sleepy_cat23"
    $ donation_amount = "100"
    $ donation_message = "bro this is content"
    $ donation_visible = True
    show screen donation_popup
    play sound "audio/notification_chime.ogg"
    pause 4
    hide screen donation_popup
    $ donation_visible = False

    p "You people are unbelievable."

    $ current_menu_caption = "WHAT SHOULD I DO?"

    menu:

        "Listen to Chat: Investigate the shadow behind the SUV":
            scene black
            with fade
            "You get a closer look at the SUV. But found nothing."
            p "I didn't see anyone nearby. I should keep walking to the store."
            $ chat_malice += 50
            $ viewers += 500

            pause 3.0

            jump reach_store
        
        "Ignore Chat: Keep head down and walk quickly towards the store":
            p "I don't think there's anything to investigate."
            $ chat_malice -= 10
            $ viewers -= 50
            scene black
            with fade
            $ chat_messages.append("Doomplayer7: Coward!")   
            pause 3.0

            jump reach_store

label reach_store:

    scene convenience_store_ext
    with fade

    $ chat_messages.append("MochiToast: WE MADE IT")
    pause 0.5
    $ chat_messages.append("ByteBunny: how late is it there?")
    pause 0.5
    $ chat_messages.append("PxlKnight: GET THE RAMEN")
    pause 0.5
    $ chat_messages.append("NekoByte: why does this feel comforting")
    pause 0.5


    p "(Still open... lucky.)"
    p "Guess this convenience store really never sleeps. Let's go inside." 

    stop music fadeout 1.5
    scene black
    with fade

    play sound "audio/convenience_store_door_chime_16bit_44.ogg"
    $ renpy.pause(3.0, hard=True)

    play sound "audio/store_automatic_door.ogg"
    $ renpy.pause(4.0, hard=True)

    #"The automatic doors slide open with a soft chime."

    scene cashier_empty
    with fade

    $ chat_messages.append("Lunar.exe: that door chime")
    pause 0.5
    $ chat_messages.append("SodaPop: this place is completely empty")
    pause 0.5
    $ chat_messages.append("NoSleepClub: where's the cashier?")
    pause 0.5

    play music "audio/fluoresent_light_hum_and_refrigerator.ogg"

    "The counter is empty."

    p "Hello?"
    
    "No answer. The refrigerator hums."

    o "Be right there!"

    p "No worries. I will just grab some snacks from the shelves."

    scene convenience_store_int
    with fade

    $ chat_messages.append("ramen09: Finally, food.")
    pause 1.2
    $ chat_messages.append("9ukiyo: Grab chips.")
    pause 1
    $ chat_messages.append("theKid7: Instant noodles!!")
    pause 1
    $ chat_messages.append("ToastLord: SKULL ENERGY 👀")
    pause 1.2
    $ chat_messages.append("ByteBunny: hydration is important")
    pause 1.2
    $ chat_messages.append("CloudyCat: drink water!!! 🦆🌊")
    pause 1.2


    $ current_menu_caption = "WHAT SHOULD I BUY?"

    menu:

        "Buy potato chips.":
            play sound "audio/packet_pickup.ogg"
            $ renpy.pause(4.0, hard=True)

            menu:
                "Buy cup ramen.":
                    play sound "audio/packet_pickup.ogg"
                    $ renpy.pause(4.0, hard=True)
                    jump act3

                "That's enough for me.":
                    jump act3

        "Buy cup ramen.":
            play sound "audio/packet_pickup.ogg"
            $ renpy.pause(4.0, hard=True)

            menu:
                "Buy potato chips.":
                    play sound "audio/packet_pickup.ogg"
                    $ renpy.pause(4.0, hard=True)
                    jump act3

                "That's enough for me.":
                    jump act3

label act3:

    pause 2.0

    $ chat_messages.append("ano999kr: Grab the new Skull Energy drink.")
    pause 1.2
    $ chat_messages.append("1flo4: REALLY?? At this store??")
    pause 1.2
    $ chat_messages.append("SodaPop: aisle 3")
    pause 1.2
    $ chat_messages.append("raraeae01: Buy it! First impressions on stream!")
    pause 1.2
    $ chat_messages.append("ano999kr: Yup. Right in front.")
    pause 1.2
    $ chat_messages.append("CloudyCat: BUY BUY BUY")
    pause 1.2
    $ chat_messages.append("PxlKnight: chat demands a taste test")
    pause 1

    $ current_menu_caption = "SHOULD I BUY THAT DRINK?"

    menu:

        "Buy the Skull Energy Drink.":
            $ chat_malice += 30
            $ viewers += 800
            $ buy_drink = True
            jump talk_with_cashier

        "Don't buy it. I just needed some snacks.":
            $ chat_malice -= 10
            $ viewers -= 50
            jump talk_with_cashier

label talk_with_cashier:

    scene cashier 
    with fade

    "The cashier scans the items."

    $ chat_messages.append("SleepyFox: how much did that cost?")
    pause 1
    $ chat_messages.append("VoidWalker: receipt check")
    pause 1

    s "That's all?"
    p "Yep."

    $ chat_messages.append("ByteBunny: LET'S GO HOME")
    pause 1
    $ chat_messages.append("CloudyCat: home stretch")
    pause 1
    $ chat_messages.append("Mango.exe: don't forget the drink")
    pause 1

    play sound "audio/scanner_beeping_sound.ogg"
    $ renpy.pause(9.0, hard=True)
    
    if chat_malice > 30:
        jump danger

    else:
        jump safe 

label danger:
    scene cashier 

    "The cashier bags the items. He briefly looks outside towards the store entrance. Then back at you."

    $ chat_messages.append("Caffeinated: thank the cashier")
    pause 1
    $ chat_messages.append("Lunar.exe: bro works night shift")
    pause 1
    $ chat_messages.append("NekoByte: cashier looks tired")
    pause 1


    s "...Did you come here by yourself?"
    p "...Yeah."
    s "You are sure?"
    p "What do you mean?"
    s "Never mind. Thought I saw someone outside a few minutes ago."

    scene black
    with fade 

    "You instinctively glance toward the automatic doors. Nothing."

    scene cashier 
    with fade

    s "...Probably just my imagination." 
    s "Take care."

    jump return_to_street

label safe:

    c "*smile slightly* Midnight snacks?"
    p "You caught me."
    
    $ chat_messages.append("Caffeinated: thank the cashier")
    pause 1
    c "Don't worry. Half my customers after eleven are here because of late night snacks."
    $ chat_messages.append("Lunar.exe: bro works night shift")
    pause 1
    "You take the bag from the cashier and pay the bill."
    $ chat_messages.append("NekoByte: cashier looks tired")
    pause 1
    c "Take care heading home."
    p "Will do."

    jump return_to_street
    
label return_to_street:

    scene black 
    with fade

    play sound "audio/footsteps_ongravel.ogg"
    $ renpy.pause(8.0,hard=True)

    scene return_street
    with fade

    $ chat_messages.append("PixelPanda: snack acquired")
    pause 1
    $ chat_messages.append("ramen09: TIME TO GO HOME")
    pause 1
    $ chat_messages.append("MochiToast: mission successful with respect")
    pause 1
    $ chat_messages.append("SodaPop: amazing stream tonight")
    pause 1
    $ chat_messages.append("ramen09: today's stream was amazing")
    pause 1
    $ chat_messages.append("anokkr09: yupp! totally good")
    pause 1

    p "*Yawns*"
    $ chat_messages.append("damn7: good night guys")
    pause 1
    $ chat_messages.append("Caffeinated: almost home")
    pause 1
    $ chat_messages.append("rararaea: late night streams are underrrated")
    pause 1
    $ chat_messages.append("Mango.exe: end stream when you get back")
    pause 1

    p "(Long walk back... Kinda thirsty.)"

    $ chat_messages.append("ByteBunny: this turned into a walking stream")
    pause 1
    $ chat_messages.append("anokkr09: told you guys the SUV was nothing")
    pause 1

    if buy_drink:

        $ current_menu_caption = "SHOULD I DRINK FROM THAT CAN?"

        menu:
            "Drink it":
                jump drunk

            "Save it for later.":
                $ chat_malice -= 5
                jump stats_check

    else:
        p "(I think I should have bought that drink. But anyways... let's go home.)"
        jump stats_check

label stats_check:

    if chat_malice < -10:
        jump good_ending2     # safe... for now

    elif chat_malice > -10 and chat_malice < 50 :
        jump act4          #qte

    else:
        jump bad_end_time_waste    #time waste

transform blur_in:
    blur 0.0
    linear 1.0 blur 15.0

transform blur_out:
    blur 15.0
    linear 1.0 blur 0.0

label drunk:

    scene black 
    with fade 
    play sound "audio/beer_can_open_and_drink.ogg"
    $ renpy.pause(7.0, hard=True)

    play sound "audio/heartbeat_fast.ogg" loop

    p "..."

    $ chat_messages.append("UnknownViewer: Don't look behind you.")
    pause 1
    $ chat_messages.append("NekoByte: behind the SUV")
    pause 1
    $ chat_messages.append("Lunar.exe: DON'T TURN AROUND")
    pause 1
    $ chat_messages.append("ToastLord: KEEP WALKING")
    pause 1
    $ chat_messages.append("StaticRain: Someone is following you.")
    pause 1
    $ chat_messages.append("PixelPanda: WHO ARE THESE NEW ACCOUNTS")
    pause 1

    scene return_street at blur_in

    p "Why do I feel so dizzy?"

    $ chat_messages.append("Caffeinated: dude")
    pause 1
    $ chat_messages.append("NekoByte: STOP READING CHAT")
    pause 1
    $ chat_messages.append("ByteBunny: LOOK BEHIND YOU")
    pause 1
    $ chat_messages.append("CloudyCat: NO NO NO")
    pause 1
    $ chat_messages.append("GhostedUser: ...")
    pause 1

    hide screen livestream_chat
    hide screen livestream_status

    scene return_street at blur_out

    pause 1.0

    scene return_street at blur_in

    pause 1.0

    scene return_street at blur_out

    p "Was that drink stronger than I expected?"

    scene return_street at blur_in

    "Your footsteps become unsteady."

    "You heard another footsteps approaching from behind."

    "Your legs refuse to cooperate."

    scene black

    stop sound

    play sound "audio/sharp_impact_man_os.ogg"
    $ renpy.pause(2.0, hard=True)

    "Everything goes black."

    play sound "audio/signallost.ogg"

    show text "CONNECTION LOST" at truecenter
    pause 2
    hide text

    play music "audio/timbre_dreamy_loopable_excerpt_of_tim_kahns.ogg" fadein 1.5

    call news_report_bad from _call_news_report_bad

    call show_ending("Bad End", "ENDING (3/7): MYSTERIOUS BEVERAGE", "Consumed suspicious beverage without checking the label. Reading the contents would've taken approximately 5 seconds.") from _call_show_ending_1
    

    return             #drunkard

label good_ending2:

    scene apartment
    with fade

    p "Finally home."
    "You lock the door."

    scene black
    with fade

    play sound "audio/door_opening_and_closing_7.ogg"
    $ renpy.pause(6.0, hard=True)

    scene stream_setup
    with fade 

    play music "audio/sad_relaxing_lo_fi_melody_loop.ogg" fadein 2.0

    p "Guys, let's get back to our gameplay."
    "The rest of the night passes peacefully."

    pause 1.5

    hide screen livestream_chat
    hide screen livestream_status

    call show_ending("Good End", "ENDING (2/7): SAFE... FOR NOW", "Good job. You get home safely. ...Probably?") from _call_show_ending_2
    

    return          #safe... for now

label bad_end_time_waste:

    scene return_street

    $ chat_messages.append("CloudyCat: cozy")
    pause 1
    $ chat_messages.append("NekoByte: behind the SUV")
    pause 1
    $ chat_messages.append("Lunar.exe: DON'T TURN AROUND")
    pause 1
    $ chat_messages.append("ToastLord: KEEP WALKING")
    pause 1
    $ chat_messages.append("StaticRain: Someone is following you.")
    pause 1
    $ chat_messages.append("PixelPanda: WHO ARE THESE NEW ACCOUNTS")
    pause 1

    p "It took a lot more time than I expected..."
    pause 1

    play sound "audio/egomassive__rustle.ogg"

    $ chat_messages.append("UnknownViewer: Don't look behind you.")
    pause 1
    $ chat_messages.append("NekoByte: behind the SUV")
    pause 1
    $ chat_messages.append("Lunar.exe: DON'T TURN AROUND")
    pause 1
    $ chat_messages.append("ToastLord: KEEP WALKING")
    pause 1
    $ chat_messages.append("StaticRain: Someone is following you.")
    pause 1
    $ chat_messages.append("PixelPanda: WHO ARE THESE NEW ACCOUNTS")
    pause 1

    p "Huh?"
    scene black 

    play sound "audio/sharp_impact_man_os.ogg"
    $ renpy.pause(2.0, hard=True)

    hide screen livestream_chat
    hide screen livestream_status

    "Everything goes black."

    play sound "audio/signallost.ogg"

    show text "CONNECTION LOST" at truecenter
    pause 2
    hide text

    play music "audio/timbre_dreamy_loopable_excerpt_of_tim_kahns.ogg" fadein 1.5

    call news_report_bad from _call_news_report_bad_1

    call show_ending("Bad End", "ENDING (4/7): TOO CURIOUS", "Curiosity has its own consequences.") from _call_show_ending_3
    

    return              #

label act4:

    scene return_street

    play sound "audio/egomassive__rustle.ogg"
        
    p "... "
    p "Huh?"
    
    $ current_menu_caption = "WHAT WAS THAT SOUND?"

    menu:
        "Look behind.":
            jump stalker_seen

        "Ignore it.":
            jump bad_end_ignore
            

label stalker_seen:
     scene stalker

     play sound "audio/cinematic_bass_hit_with_claves.ogg"

     p "What the-"
     "A figure stands several meters away."
     "Then..."
     "It starts running."

     scene black

     jump qte_run

screen qte_smash_screen(target_score=100, drain_rate=15.0):
    timer 0.1 action If(qte_score > 0, SetVariable("qte_score", qte_score - (drain_rate * 0.20)), None) repeat True
    timer 0.1 action If(qte_score <= 0, [Hide("qte_smash_screen"), Jump("qte_fail")], None) repeat True

    # Visual progress bar
    vbox:
        xalign 0.5
        yalign 0.3
        spacing 10
        text "SMASH SPACEBAR!" xalign 0.5 size 30
        bar value qte_score range target_score xsize 500 xalign 0.5

    key "K_SPACE" action If(qte_score < target_score,
        [
            If(qte_score + 8 >= target_score, [Hide("qte_smash_screen"), Jump("qte_success")], SetVariable("qte_score", qte_score + 8))
        ],
        None)

label qte_run:

    $ qte_score = 50.0

    "RUN!!"

    call screen qte_smash_screen(target_score=100, drain_rate=20.0)

label qte_success:

    scene black

    $ chat_messages.append("PixelPanda: KEEP GOING")
    pause 1
    $ chat_messages.append("MochiToast: DON'T STOP")
    pause 1
    $ chat_messages.append("RamenMain: HOME IS RIGHT THERE")
    pause 1

    play sound "audio/footsteps_while_running_on_wood.ogg"
    $ renpy.pause(2.0, hard=True)

    $ chat_messages.append("Caffeinated: GO GO GO")
    pause 1
    $ chat_messages.append("NekoByte: DO NOT LOOK BACK")
    pause 1
    $ chat_messages.append("PxlKnight: DOOR DOOR DOOR")
    pause 2

    play sound "audio/running_stopping_panting.ogg"
    $ renpy.pause(3.5, hard=True)

    $ chat_messages.append("Caffeinated: GO GO GO")
    pause 1
    $ chat_messages.append("GhostedUser: ...")
    pause 1

    scene apartment
    with fade

    # panting sound
    p "Hah..."
    p "Hah..."
    p "Come on..."
    p "Come on!"

    $ chat_messages.append("PixelPanda: KEEP GOING")
    pause 1
    $ chat_messages.append("MochiToast: YES DOOR")
    pause 1
    $ chat_messages.append("RamenMain: DOOR...FAST")
    pause 1

    hide screen livestream_chat

    scene black
    with fade

    $ chat_messages.append("PixelPanda: ARE YOU OKAY")
    pause 1
    $ chat_messages.append("MochiToast: holy crap")
    pause 1
    $ chat_messages.append("SleepyFox: lock EVERYTHING")
    pause 1

    $ renpy.pause(2.0)
    # door locking

    play sound "audio/door_slam_open_close.ogg"
    $ renpy.pause(5.0, hard=True)

    $ chat_messages.append("ToastLord: that was terrifying")
    pause 1
    $ chat_messages.append("VoidWalker: PLEASE end the stream")
    pause 1
    $ chat_messages.append("RamenMain: call the police")
    pause 1
    $ chat_messages.append("ByteBunny: No, we're staying until police arrive")
    pause 1

    "You slam the door shut."

    play sound "audio/deadbolt_and_doorknob_lock.ogg"
    $ renpy.pause(1.2, hard=True)

    "Click."
    "Click."
    "Chain."

    play sound "audio/dialing_numbers.ogg"
    $ renpy.pause(1.2, hard=True)
    play sound "audio/diallinganswerphone.ogg"
    $ renpy.pause(11.0, hard=True)

    p "..."

    p "Police?"
    p "Someone followed me home. He is carrying a weapon too."

    hide screen livestream_chat
    hide screen livestream_status

    pause 1.42

    play sound "audio/heartbeat_fast.ogg"
    $ renpy.pause(5.0, hard=True)

    "Several minutes later..."

    play sound "audio/police_siren.ogg"
    $ renpy.pause(5.0, hard=True)
    
    play music "audio/sad_relaxing_lo_fi_melody_loop.ogg" fadein 5.0
    stop sound fadeout 10.0


    #police siren
    "Police officers arrested the suspect nearby."

    call news_report_good from _call_news_report_good

    call show_ending("Good End", "ENDING (5/7): NIGHTMARE OVER", "Nice reflexes. Chat would be proud of you.") from _call_show_ending_4
    

    #jump good_end
    return

label qte_fail:
    scene killed  

    p "What the-"

    scene black

    $ chat_messages.append("PixelPanda: RUN")
    pause 1
    $ chat_messages.append("NekoByte: WHAT IS HAPPENING")
    pause 1
    $ chat_messages.append("MochiToast: STREAMER??")
    pause 1
    $ chat_messages.append("SleepyFox: HELLO???")
    pause 1
    $ chat_messages.append("ToastLord: SOMEONE CALL THE POLICE")
    pause 1
    $ chat_messages.append("Caffeinated: WHAT JUST HAPPENED")
    pause 1
    $ chat_messages.append("VoidWalker: IS THIS A GLITCH?")
    pause 1
    $ chat_messages.append("Mango.exe: STREAM???")
    pause 1

    play sound "audio/sharp_impact_man_os.ogg"
    $ renpy.pause(2.0, hard=True)

    hide screen livestream_chat
    hide screen livestream_status
    pause 1.5

    #glitch sound
    play sound "audio/signallost.ogg"

    show text "CONNECTION LOST" at truecenter
    pause 2
    hide text

    play music "audio/timbre_dreamy_loopable_excerpt_of_tim_kahns.ogg" fadein 1.5

    call news_report_bad from _call_news_report_bad_2

    call show_ending("Bad End", "ENDING (6/7): TOO SLOW", "Questionable reflexes... The SMASH SPACEBAR! button was not for decoration.") from _call_show_ending_5
    

    return               #bad reflex
    

label bad_end_ignore:

    p "Probably nothing."
    p "I'm almost home anyway."

    $ chat_messages.append("UnknownViewer: Don't look behind you.")
    pause 1
    $ chat_messages.append("NekoByte: behind the SUV")
    pause 1
    $ chat_messages.append("Lunar.exe: DON'T TURN AROUND")
    pause 1
    $ chat_messages.append("ToastLord: KEEP WALKING")
    pause 1
    $ chat_messages.append("StaticRain: Someone is following you.")
    pause 1
    $ chat_messages.append("PixelPanda: WHO ARE THESE NEW ACCOUNTS")
    pause 1

    #play sound "audio/footsteps_behind.ogg"
    pause 1.5
    p "..."

    pause 0.8

    scene black
    with fade

    $ chat_messages.append("PixelPanda: RUN")
    pause 1
    $ chat_messages.append("NekoByte: WHAT IS HAPPENING")
    pause 1
    $ chat_messages.append("MochiToast: STREAMER??")
    pause 1
    $ chat_messages.append("SleepyFox: HELLO???")
    pause 1
    $ chat_messages.append("ToastLord: SOMEONE CALL THE POLICE")
    pause 1
    $ chat_messages.append("Caffeinated: WHAT JUST HAPPENED")
    pause 1
    $ chat_messages.append("VoidWalker: IS THIS A GLITCH?")
    pause 1
    $ chat_messages.append("Mango.exe: STREAM???")
    pause 1

    play sound "audio/sharp_impact_man_os.ogg"
    $ renpy.pause(2.0, hard=True)

    hide screen livestream_chat
    hide screen livestream_status
    pause 1.5
    
    play sound "audio/signallost.ogg"

    show text "CONNECTION LOST" at truecenter
    pause 2
    hide text

    play music "audio/timbre_dreamy_loopable_excerpt_of_tim_kahns.ogg" fadein 1.5

    call news_report_bad from _call_news_report_bad_3

    call show_ending("Bad End", "ENDING (7/7): SHOULD'VE LOOKED BEHIND", "Hearing strange noises and ignoring them. Bold strategy.") from _call_show_ending_6
    

    return




    
    


