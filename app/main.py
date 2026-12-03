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

# create a static dictionary of object types and their mutability
type_dict = {
    "list" : "mutable",
    "dict" : "mutable",
    "set"  : "mutable",
    "int" : "immutable",
    "float" : "immutable",
    "str" : "immutable",
    "tuple" : "immutable",
    "bool" : "immutable",
    "bytes" : "immutable"
}

# place all the given variables into a list for iterative processing
var_list = [
    lucky_number,
    pi, one_is_a_prime_number,
    name,
    my_favourite_films,
    profile_info,
    marks,
    collection_of_coins
]

# create temp lists to hold mut and immut variables
mut_list = []
immut_list = []

for vn in range(0, len(var_list)):
    obj_type_raw = str(type(var_list[vn]))  # obtain raw object type
    obj_type = obj_type_raw[8 : len(obj_type_raw) - 2]  # extract information
    mut_immut = type_dict[obj_type]  # look up their mutability
    if mut_immut == "mutable" :  # populate respective mut or immut lists
        mut_list.append(var_list[vn])
    else:
        immut_list.append(var_list[vn])
# populate the result output dictionary
sorted_variables = {
    "mutable" : mut_list,
    "immutable" : immut_list
}
