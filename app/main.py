"""
Mutable and Immutable
Implement the task:
There are 8 variables of different data types in the main module.
Your task is to create dictionary sorted_variables with two keys:
"mutable" and "immutable".
Each value should be equal to a list that contains all variables
of corresponding type.

Example with other variables:
    a = 123
    b = []
    c = "Hi!"
    d = [1, 2]

    sorted_variables = {
        "mutable": [b, d],
        "immutable": [a, c]
    }
"""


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


def mutability_check(test_variables: list) -> dict:
    result = {"mutable": [], "immutable": []}
    for item in test_variables:
        if isinstance(item, (list, set, dict)):
            result["mutable"].append(item)
        elif isinstance(item, (str, int, float, tuple)):
            result["immutable"].append(item)
    return result


list_of_args = [
    lucky_number,
    pi,
    one_is_a_prime_number,
    name,
    my_favourite_films,
    profile_info,
    marks,
    collection_of_coins]
sorted_variables = mutability_check(list_of_args)
