# Finding, Replacing, and Stripping

sentence = "   Python is amazing   "

print(sentence.find("is"))
print(sentence.index("Python"))

new_sentence = sentence.replace("amazing", "powerful")
print(new_sentence)

print(sentence.strip())
print(sentence.lstrip())
print(sentence.rstrip())