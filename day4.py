#question1
subject_marks = [80, 90, 70, 85, 95]

max_marks= max(subject_marks)
min_marks= min(subject_marks)
average_marks= sum(subject_marks)/len(subject_marks)

print("highest Marks  :",  max_marks )
print("Lowest Marks:", min_marks)
print("Average Marks:", average_marks)

#question 2
friends={
    "rishabh shukla": "c++ ",
    "naitik singhal": "python ",
    "ishant yadav": "java ",
    "om kumar" : "javascript "
}
for friend, language in friends.items():
    print(friend + " loves " + language)

#question 3
sentence = "python is easy and python is powerful"

word_count ={}
for word in sentence.split():
    word_count[word] = word_count.get(word, 0) + 1

print(word_count)
#question 4
even_numbers = [ n for n in range(1, 51) if n % 2 == 0]
print(even_numbers)