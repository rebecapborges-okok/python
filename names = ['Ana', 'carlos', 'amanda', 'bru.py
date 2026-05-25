user_answers = ["Yes", "", "No", "", "Maybe", "", "Yes"]

# Create a new list without empty answers
# using filter with a lambda expression
new_list = list(filter(lambda x: len(x) > 0, user_answers))

# Display the cleaned list of answers
print(new_list)