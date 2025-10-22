import pandas as pd
import csv

#I will try to have it displayed
#with open('pokemon.csv', 'r', newline='') as csvfile:
#    csv_reader =csv.reader(csvfile)

#    for row in csv_reader:
#        print(row)

pk = pd.read_csv('pokemon.csv')

print("displaying first 5 columns and rows")
print(pk.head())
print("displaying last 5 columns and rows")
print(pk.tail())


print("\nInstead of using 'pokemon.csv', I can just use pk")
print("displays the rows and column")

print(f"Rows: {pk.shape[0]}, Columns: {pk.shape[1]}")


pokemon = pk[["name", "hp", "attack", "defense", "sp_attack", "sp_defense", "speed"]]
print(f"Displaying all the generation")
print(pokemon)

#for displaying the stats of a pokemon
for i in range(150,180):
    print(pokemon.iloc[i])
    print("---")


