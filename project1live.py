import speech_recognition as sr
import pygame as pg
import time as t
import random as r
import turtle as tur
from PIL import Image

def blind_game():
    print("The game is initializing, please wait...")
    print("Note: Control the player coordinates using the commands: 'top', 'down', 'right', 'left'")

    pg.mixer.init()
    r1 = sr.Recognizer()
    
    screen = tur.Screen()
    screen.bgcolor("black")
    
    s = tur.Turtle()
    s.hideturtle() 
    s.shape("turtle")
    s.width(5) 
    colors = ["cyan", "magenta", "yellow", "lime", "orange"]

    player_x, player_y = 0, 0
    exit_x, exit_y = r.randint(2, 4), r.randint(2, 4)
    
    trap_x, trap_y = r.randint(1, 3), r.randint(1, 3)
    while trap_x == exit_x and trap_y == exit_y:
        trap_x, trap_y = r.randint(1, 3), r.randint(1, 3)

    playing = True
    moves = 0
    max_moves = 15

    while playing:
        if moves >= max_moves:
            print("You ran out of moves. Game over.")
            break
            
        if player_x == trap_x and player_y == trap_y:
            print("You fell into a trap. Game over.")
            break

        dist = abs(exit_x - player_x) + abs(exit_y - player_y)
        
        if dist == 0:
            print(f"Congrats! You found the exit. Total moves: {moves}")
            pg.mixer.music.load(r"C:\Users\V.R YASSWANT\Downloads\make_more_sound-8-bit-video-game-win-level-sound-version-1-145827 (1).mp3")
            pg.mixer.music.play()
            
            try:
                img = Image.open(r"C:\Users\V.R YASSWANT\Downloads\images (1).jpg")
                img.show()
            except FileNotFoundError:
                print("Victory image not found.")
                
            t.sleep(3)  
            break
        elif dist <= 2:
            print("High pitch is playing... Exit is close.")
            pg.mixer.music.load(r"C:\Users\V.R YASSWANT\Downloads\freesound_community-sonar-107581 (1).mp3")
            pg.mixer.music.play()
        elif dist <= 4:
            print("Medium pitch is playing... You are getting closer.")
            pg.mixer.music.load(r"C:\Users\V.R YASSWANT\Downloads\voicebosch-sonar-183436 (1).mp3")
            pg.mixer.music.play()
        else:
            print("Low pitch is playing... You are very far from the exit.")
            pg.mixer.music.load(r"C:\Users\V.R YASSWANT\Downloads\magiaz-submarine_sonar-422521 (1).mp3")
            pg.mixer.music.play()

        t.sleep(1.5)

        with sr.Microphone() as source:
            print(f"Give the command (top, down, right, left). Moves left: {max_moves - moves}")
            try:
                audio = r1.listen(source, timeout=3, phrase_time_limit=3)
                command = r1.recognize_google(audio).lower()
                print("Received command:", command)

                s.color(r.choice(colors))

                if "top" in command:
                    if player_y < 4:
                        player_y += 1
                        s.setheading(90)
                        s.forward(100)
                        print("Moved up")
                    else:
                        print("Sorry, cannot move. It is a wall.")
                elif "down" in command:
                    if player_y > 0:
                        player_y -= 1
                        s.setheading(270)
                        s.forward(100)
                        print("Moved down")
                    else:
                        print("Sorry, cannot move. It is a wall.")
                elif "right" in command:
                    if player_x < 4:
                        player_x += 1
                        s.setheading(0)
                        s.forward(100)
                        print("Moved right")
                    else:
                        print("Sorry, cannot move. It is a wall.")
                elif "left" in command:
                    if player_x > 0:
                        player_x -= 1
                        s.setheading(180)
                        s.forward(100)
                        print("Moved left")
                    else:
                        print("Sorry, cannot move. It is a wall.")
                else:
                    print("Unrecognizable direction. Try again.")
                    
                moves += 1
                
            except sr.WaitTimeoutError:
                print("Silence detected. You must keep moving.")
            except sr.UnknownValueError:
                print("Unclear audio. Speak clearly.")
            except sr.RequestError:
                print("Speech service down. Check your internet connection.")
                
    s.showturtle()
    tur.done()
    
if __name__ == "__main__":
    blind_game()
