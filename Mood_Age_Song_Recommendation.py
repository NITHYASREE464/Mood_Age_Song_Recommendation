# Store scores for each type of song
scores = {
    "Melody": 0,
    "Party": 0,
    "Motivational": 0,
    "Relaxing": 0
}

# Take input from user
age = int(input("Enter age: "))
mood = input("Enter mood (happy / sad / energetic / calm): ").strip().lower()

# Add score based on mood
if mood == "happy":
    scores["Party"] = scores["Party"] + 1
elif mood == "sad":
    scores["Melody"] = scores["Melody"] + 1
elif mood == "energetic":
    scores["Motivational"] = scores["Motivational"] + 1
elif mood == "calm":
    scores["Relaxing"] = scores["Relaxing"] + 1

# Add score based on age
if age < 18:
    scores["Party"] = scores["Party"] + 1
elif age >= 18 and age <= 35:
    scores["Motivational"] = scores["Motivational"] + 1
else:
    scores["Melody"] = scores["Melody"] + 1
    scores["Relaxing"] = scores["Relaxing"] + 1

# Find song type with highest score
final_choice = max(scores, key=scores.get)

# Display results
print("\nSong Scores:")
for s in scores:
    print(s, ":", scores[s])

print("\nRecommended Song Type:", final_choice)

print("\nReason:")
print("The recommendation is decided using both age and mood,")
print("where each condition increases the score of suitable song types.")
