def create_name(first_name, last_name):
    first_name = first_name.capitalize()
    last_name = last_name.capitalize()

    full_name = first_name + " " + last_name
    return full_name


name = create_name("rezwanul", "hoque")
print(name)

