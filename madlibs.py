# Create a program where the files noun.txt and verbs. txt are read and fill in
# the blanks for a story.

noun_file = open("nouns.txt", 'r')
verb_file = open("verbs.txt", 'r')

#Create a list of tuples containing the (verb, noun) pairs
noun_verb_pairs = []

for verb in verb_file:
    noun_verb_pairs.append((verb.strip(), noun_file.readline().strip()))

# Close the files now that we are done reading
noun_file.close()
verb_file.close()

# The story as f-strings and replacement via the 2-dim data constructed above
story_line_one = f"Jenny {noun_verb_pairs[0][0]} on the {noun_verb_pairs[0][1]}."
story_line_two = f"She then {noun_verb_pairs[1][0]} control of her {noun_verb_pairs[1][1]}."
story_line_three = f"Her {noun_verb_pairs[2][1]} is {noun_verb_pairs[2][0]} in the ditch as her parents drive by."
story_line_four = f"They {noun_verb_pairs[3][0]} things would never be the same again."

print(story_line_one)
print(story_line_two)
print(story_line_three)
print(story_line_four)