minutes=int(input("enter time in minutes : "))
days=24*60
years=165*days
y=minutes//years
d=(minutes%years)//days

print(f"minutes is {minutes} and years is {y} and days is {d}")