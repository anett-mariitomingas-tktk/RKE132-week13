from animal import animal, cat, dog

my_cat = cat("Fluffy")
my_dog = dog("Rex")

neighbours_dog = dog("Chilly")

# my_dog.dog_sees(neighbours_dog)
my_dog.dog_sees(my_cat)

my_cat.cat_sees(my_dog)