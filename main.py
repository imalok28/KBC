questions=[["who is ms dhoni ?","footballer","actor","crickter","dancer",3],
          ["who won world cup of 2024 ?","India","Pakistan","Srilanka","Australia",1],
          ["Ms dhoni play in which ipl team ?","rcb","csk","mi","lsg",2],
          ["Hardik pandya play in which ipl team ?","rcb","csk","mi","lsg",3],
          ["Virat kohli play in which ipl team?","rcb","csk","mi","lsg",1]]
prizes=[1000,2000,3000,400,5000]
for question in questions:
    i=0
    print(question[0])
    print(f"a. {question[1]}")
    print(f"b. {question[2]}")
    print(f"c. {question[3]}")
    print(f"d. {question[4]}")

# check the answer
    a=int(input("Enter your answer a for 1 b for 2 c for 3 d for 4\n"))
    if a==question[5]:
        print("correct")
    else:
        print("incorrect")
        break
    print(f"you won {prizes[i]}")
    i+=1


    
    



    