print("Hello! This is a quiz game")
print("Before starting please follow 1 rule: write 1st letter of each word in capital letter\nAll the best!")

cat = input("Choose the category to continue: India or Technology\n")



if cat == 'India':
    print("Level 1 Easy")

    question1 = input("Q1. What is India's National flag called in Hindi? \nAnswer: ")
    if question1 == 'Tiranga':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is Tiranga. Better luck next time!")

    question2 = input("Q2. Who is India's Prime Minister \nAnswer: ")
    if question2 == 'Narendra Modi':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is Narendra Modi. Better luck next time")

    question3 = input("Q3. Which festival is known as the 'Festival of Lights'?\nAnswer: ")
    if question3 == 'Diwali':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is 'Diwali'. Better luck next time")

    print("Level 2 Medium")

    question4 = input("Q4. Which city is known as the 'City of Lakes'?\nAnswer: ")
    if question4 == 'Udaipur':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is 'Udaipur'. Better luck next time")

    question5 = input("Q5. What is the full form of 'GST'?\nAnswer: ")
    if question5 == 'Goods And Services Tax':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is 'Goods And Services Tax'. Better luck next time")

    question6 = input("Q6. The 'Tiger of Mysore' refers to which historical figure?\nAnswer: ")
    if question6 == 'Tipu Sultan':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is 'Tipu Sultan'. Better luck next time")

    question7 = input("Q7. Which city is known as the 'Queen of the Arabian Sea'?\nAnswer: ")
    if question7 == 'Kochi':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is 'Kochi'. Better luck next time")

    question8 = input("Q8. In which state is the Khasi language primarily spoken?\nAnswer: ")
    if question8 == 'Meghalaya':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is Meghalaya. Better luck next time")

    print("Level 3 Hard")

    question9 = input("Q9. Which river is known as the longest river in India, though part of its course is outside the country?\nAnswer: ")
    if question9 == 'Indus':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is Indus. Better luck next time")

    question10 = input("Q10. Which city is known as the 'Silicon Valley of India'?\nAnswer: ")
    if question10 == 'Bengaluru':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is Bengaluru. Better luck next time")

    question11 = input("Q11. What is the name of the new parliament building inaugurated in 2023?\nAnswer: ")
    if question11 == 'Central Vista':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is Central Vista. Better luck next time")

    question12 = input("Q12. The 'Retired Sportsperson Empowerment Training' (RESET) Programme was launched by which ministry?\nAnswer: ")
    if question12 == 'Ministry of Youth Affairs and Sports':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is 'Ministry of Youth Affairs and Sports'. Better luck next time")
# this always runs no matter right or wrong
    print("🎉 You have completed the quiz. Thank you for playing!")
    print("🎉🎉 Congratulations! Well done! 🏅🏅")
    input("Press Enter to exit...")


elif cat == 'Technology':
    tq1 = input("Q1. Which of the following is a type of system software?(Choose A, B or C in all questions)\nA. Word processor\nB. Operating system\nC. Web browser\nAnswer: ")
    if tq1 == 'B':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is 'B. Operating system'. Better luck next time")

    tq2 = input("Q2. What does RAM stand for?\nA. Read-Access Memory\nB. Read-Access Machine\nC. Random-Access Machine\nD. Random-Access Memory\nAnswer: ")
    if tq2 == 'D':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is D. Random-Access Memory. Better luck next time")

    tq3 = input("Q3. What is the purpose of a firewall?\nA. Speed up internet\nB. Protect against unauthorized access\nC. Store data in cloud\nD. Display GUI\nAnswer: ")
    if tq3 == 'B':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is B. Protect against unauthorized access. Better luck next time")

    tq4 = input("Q4. What is the World Wide Web (WWW)?\nA. A single central computer\nB. Global system of interconnected documents\nC. A programming language\nD. A physical network\nAnswer: ")
    if tq4 == 'B':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is B. Global system of interconnected documents. Better luck next time")

    tq5 = input("Q5. What proprietary technology did Apple introduce in 1991?\nA. AppleTalk\nB. QuickTime\nC. PowerPC\nD. PostScript\nAnswer: ")
    if tq5 == 'B':
        print("✅ Correct! Right answer")
    else:
        print("❌ Wrong! The right answer is B. QuickTime multimedia framework. Better luck next time")

tq6 = input ("What is the full form of Wi-Fi?\nA.Wireless Fidelity\nB. Wireless File Transfer\nC.Wireless Format\nD.Wired Fidelity")
if tq6 == 'A':
    print ("✅ Correct! Right answer")
else:
    print ("❌ Wrong! The right answer is A. Better luck next time")

# this part always runs no matter correct or wrong

    print("🎉 You have completed the quiz. Thank you for playing!")
    print("🎉🎉 Congratulations! Well done! 🏅🏅")
    input("Press Enter to exit...")
