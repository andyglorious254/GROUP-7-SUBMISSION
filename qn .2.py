subtotal=float(input("subtotal: "))
gratuity_rate=float(input("gratuity_rate(in%): "))

gratuity=subtotal * gratuity_rate/100
total=subtotal+gratuity

print(f"the gratuity  is {gratuity:.2f} and  total is {total:.2f}")