myquiz =[
    {"question":"What is India's national flag called in Hindi?","answer":"Tiranga"}
    {"question":"Who is India's Prime Minister?" , "answer":"Narendra Modi"}
]
for data in myqna :
    print ("correct")
print (data["question"])
ret = input ("enter your answer\n")
if ret ==(data["answers"]):
    print ("correct")
else:
     print ("wrong the right answer is ",(data['answers']))