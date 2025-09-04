print("Hur gammal är du?")
age = input()
age = int(age)

if age > 1 and age < 14:
    print("då ska du få en barnbijett och det kimmer att kosta 16kr")

elif age >= 15 and age < 20:
    print("då så ska du få en ungdommsbiljett, och det kommer att kosta 20 kr")

elif age >= 21 and age < 64:
    print("då så ska du ha en ordinariebiljett, och det kommer att kosta 27kr")

elif age >= 65:
    print("då du gubbe lilla då så ska du få en seniorbiljett, och det kommer att kosta dig hela 21kr")
