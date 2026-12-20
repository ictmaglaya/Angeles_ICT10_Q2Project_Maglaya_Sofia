from pyscript import document, display

friends = {'Monica Geller', 'Rachel Green' 'Ross Geller', 'Chandler Bing', 'Pheobe Buffay', 'Joey Tribbiani'}
tbbt = {'Sheldon Cooper', 'Leonard Hofstadter', 'Rajesh Koothrapali', 'Howard Wolowitz', 'Penny Hofstadter', 'Bernadet Rostenkowski', 'Amy Fowler'}
b99 = {'Raymond Holt', 'Jake Peralta', 'Amy Santiago', 'Charles Boyle', 'Rosa Diaz', 'Terry Jeffords'}
superstore = {'Amy Sosa', 'Jonah Simms', 'Dina Fox', 'Garett Mcneil', 'Mateo Liwanag', 'Cheyenne Lee', 'Glenn Sturgis', 'Sandra Kaluiokalani'}

sitcom = friends.union(tbbt, b99, superstore)

def add_character():
    new_character = document.getElementbyId(first_name).value + " " + document.getElementbyId(last_name).value
add_character()

display(sitcom + new_character)