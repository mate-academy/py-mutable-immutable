# Immutable data types
user_name = "William"         	# str
chapter_number = 6		# int
target_rate = 0.67		# float
branch_pair = ("main", "add")   	# tuple

# Mutable data types
ingredients = ["salt", "onion"] 	# list
guest_list = {"name": "email"}    # dict
direction = {"right", "left"}	  # set
buffer_data = bytearray(b"abc")	  # bytearray

sorted_variables = {
    "mutable": [ingredients, guest_list, direction, buffer_data],
    "immutable": [user_name, chapter_number, target_rate, branch_pair]
}
