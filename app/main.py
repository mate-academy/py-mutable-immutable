lucky_number = 777
pi = 3.14
one_is_a_prime_number = False
name = "Richard"
my_favourite_films = [
    "The Shawshank Redemption",
    "The Lord of the Rings: The Return of the King",
    "Pulp Fiction",
    "The Good, the Bad and the Ugly",
    "The Matrix",
]
profile_info = ("michel", "michel@gmail.com", "12345678")
marks = {
    "John": 4,
    "Sergio": 3,
}
collection_of_coins = {1, 2, 25}

# Initializing the arguments set
variables = [lucky_number, 
             pi, 
             one_is_a_prime_number, 
             name, 
             my_favourite_films, 
             profile_info, 
             marks, 
             collection_of_coins]

# Defining immutable variable's types
immutable_types = (int, float, bool, str, tuple, bytes, frozenset)
sorted_variables = {
    "immutable":[],
    "mutable":[]
}

for arg in variables:
    if type(arg) in immutable_types:
        sorted_variables["immutable"].append(arg)
    else:
        sorted_variables["mutable"].append(arg)

print(sorted_variables)
