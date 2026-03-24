mood = input("How are you feeling today? ")

if mood.lower() == "anxious":
    print("Take a deep breath. What's one thing you can control right now?")
elif mood.lower() == "sad":
    print("It's okay to feel this way. Do something small for yourself today.")
elif mood.lower() == "angry":
    print("Pause before reacting. What's really underneath this feeling?")
else:
    print("Thank you for sharing. Keep checking in with yourself.")