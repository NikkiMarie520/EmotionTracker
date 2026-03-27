# Emotion Tracker

while True:
    mood = input("How are you feeling today? (anxious, sad, angry, happy, or quit): ").lower()

    if mood == "anxious":
        print("Take a deep breath. What's one thing you can control right now?\n")
    elif mood == "sad":
        print("It's okay to feel this way. Do one small kind thing for yourself today.\n")
    elif mood == "angry":
        print("Pause before reacting. What is underneath the anger?\n")
    elif mood == "happy":
        print("That's great to hear. Hold onto what made today feel good.\n")
    elif mood == "quit":
        print("Thanks for checking in. See you next time.")
        break
    else:
        print("I didn't recognize that mood. Try anxious, sad, angry, happy, or quit.\n")
