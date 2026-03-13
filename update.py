bazar = ("Ata", "Lobon", "Holud")
print(bazar)
x = list(bazar)
x.append("Sosha")
y = tuple(x)
print(y)
x[0]= "Moida"
z = tuple(x)
print(z)