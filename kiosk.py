print(" vad vill du ha?")
print(" glass 20, korv 15, läsk 15 och godis 10 kr") 

thing = input()
cost=0

if thing == "glass":
    print("hur många glassar vill du ha?")
    cost=20

elif thing == "korv":
    print("Hur många korvar vill du ha?")
    cost=15

elif thing == "godis":
    print("Hur många godisar vill du ha?")
    cost=10

elif thing == "läsk":
    print("Hur många läskar vill du ha?")
    cost=15

amount=input()
amount = int(amount)
total_cost=amount*cost

print("Ok då blir det", total_cost,"kronor plus 1000 exstra kronor för att du var så jävla jobbig gubbe")