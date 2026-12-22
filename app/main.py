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


def classify_variables(**kwargs) -> dict:
    # inner function to check the input
    def is_immutable(obj: object) -> bool:
        # 1. in, str, float, bool are immutable
        if isinstance(obj, (int, float, str, bool, type(None))):
            return True
        # 2. function
        elif callable(obj):
            return True
        # 3. for tuple, all elements should be immutable
        elif isinstance(obj, tuple):
            return all(is_immutable(item) for item in obj)
        # 4. set、list、dict are mutable
        elif isinstance(obj, (set, list, dict)):
            return False

    res = {
        "immutable": [],
        "mutable": []
    }

    for value in kwargs.values():
        if is_immutable(value):
            res["immutable"].append(value)
        else:
            res["mutable"].append(value)
    return res


sorted_variables = classify_variables(
    lucky_number=lucky_number,
    pi=pi,
    one_is_a_prime_number=one_is_a_prime_number,
    name=name,
    my_favourite_films=my_favourite_films,
    profile_info=profile_info,
    marks=marks,
    collection_of_coins=collection_of_coins
)
