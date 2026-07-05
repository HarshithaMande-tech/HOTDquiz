score = 0

print("🐉 Welcome to the House of the Dragon Quiz! 🐉")
print("-------------------------------------------")

# Question 1
print("\n1. Who rides Caraxes?")
print("a) Daemon")
print("b) Aemond")
print("c) Jacaerys")

answer = input("Enter your answer (a/b/c): ")

if answer.lower() == "a":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is Daemon.")

# Question 2
print("\n2. What is Rhaenyra's dragon called?")
print("a) Vhagar")
print("b) Syrax")
print("c) Meleys")

answer = input("Enter your answer (a/b/c): ")

if answer.lower() == "b":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is Syrax.")

# Question 3
print("\n3. Who rides Vhagar?")
print("a) Aegon II")
print("b) Aemond")
print("c) Daemon")

answer = input("Enter your answer (a/b/c): ")

if answer.lower() == "b":
    print("Correct!")
    score += 1
else:
    print("Wrong! The correct answer is Aemond.")

# Final Score
print("\n🏆 Quiz Finished!")
print("Your Score:", score, "/ 3")

if score == 3:
    print("🔥 You are a true Targaryen!")
elif score == 2:
    print("⚔️ Great job!")
else:
    print("🐉 Time for a House of the Dragon rewatch!")