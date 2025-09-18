import datetime

print("välg ett start år")

start_year=input()
start_year=int(start_year)

print("välg en start månad")
start_month=input()
start_month=int(start_month)

print("välg en start dag")
start_day=input()
start_day=int(start_day)

print("välg ett slut år")
end_year=input()
end_year=int(end_year)

print("välg en slut månad")
end_month=input()
end_month=int(end_month)

print("välg en slut dag")
end_day=input()
end_day=int(end_day)

date_now=datetime.datetime(start_year, start_month, start_day)
date_then=datetime.datetime(end_year, end_month, end_day)

date_diff=(date_then-date_now).days

print("välj ditt Elmätarens värde vid start datum")
start_electricity_meter=input()
start_electricity_meter=int(start_electricity_meter)

print("välj ditt Elmätarens värde vid slut datum")
end_electricity_meter=input()
end_electricity_meter=int(end_electricity_meter)

el_answer=(end_electricity_meter - start_electricity_meter)
 
print("hur mycket är din dags avgift?")
daily_fee=input()
daily_fee=int(daily_fee)

print("Nu så ska jag inte dryga mig med frågorna någe mer, nu vill jag veta hur mycket din kw/h kostar")
kwh=input()
kwh=int(kwh)

pris=(date_diff * daily_fee + el_answer * kwh) * 1.25

print("Den totala kosnaden efter skatt är", pris, "kr")


