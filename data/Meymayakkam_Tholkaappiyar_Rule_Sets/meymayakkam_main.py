from meymayakkamfinal import *
import csv
from report.generate import write_to_file

#word=input("Enter the word you want to check: ")
ruleset={
    "meymayakkam":(meymayakkam1,meymayakkam2,meymayakkam3,meymayakkam4,meymayakkam5,meymayakkam6,meymayakkam7,meymayakkam8),
}

report={
'total_words':0,
'skipped_words':0,
'meymayakkam_correct':0
}

def do_meymayakkam_check(word):
    meymayakkam_checks=[]
    for check in ruleset["meymayakkam"]:
        output=check(word)
        if output==None:
            continue
        else:
            meymayakkam_checks.append(output)
    return meymayakkam_checks

# filename=input("Enter the name of the file: ")
# column_num=int(input("Enter the column number which has word to check: "))

filename='Vadasol2.csv'
column_num=2

def find_failed_rules(word, checks):
    failed_rules = [word]
    rules = ruleset["meymayakkam"]
    for itr, res in enumerate(checks):
        if not res:
            failed_rules.append(rules[itr].__name__)
    return failed_rules

correct_words = []
incorrect_words = []
with open(filename, "r+") as dataset:
    csvreader=csv.reader(dataset)
    header=next(csvreader)
    for row in csvreader:
        word=row[column_num-1]
        report['total_words']=report.get('total_words')+1
        if len(word.split())>1 or len(word)<=2:
            #This is to skip multi word (அல்லும் பகலும்) and word with single letter (தீ)
            report['skipped_words']=report.get('skipped_words')+1
            continue
        print(f"{word}: ")
        meymayakkam_checks=do_meymayakkam_check(word)
        print(f"\tMeymayakkam check for {word}:", any(meymayakkam_checks))
        
        word_and_failed_rules = find_failed_rules(word, meymayakkam_checks)
        if any(meymayakkam_checks):
            report['meymayakkam_correct']=report.get('meymayakkam_correct')+1
            correct_words.append(word_and_failed_rules)
        else:
            incorrect_words.append(word_and_failed_rules)


print(f"Report of {filename}")
print(f"மொத்த சொற்களின் எண்ணிக்கை : {report['total_words']}")
print(f"சரி பார்க்காத ஓர் எழுத்துச் சொற்கள் மற்றும் இரு சொற்களின் எண்ணிக்கை  : {report['skipped_words']}")
print(f"மெய்ம்மயக்க விதிப்படி உள்ள சொற்களின் எண்ணிக்கை  : {report['meymayakkam_correct']}")

# with open('results_correct.csv', mode='w') as correct_meyakkam_file:
#     for word in correct_words:
#         correct_meyakkam_file.write(str(word))

# with open('results_incorrect.csv', mode='w') as incorrect_meyakkam_file:
#     for word in incorrect_words:
#         incorrect_meyakkam_file.write(str(word))

write_to_file(correct_words, 'results_correct.csv')
write_to_file(incorrect_words, 'results_incorrect.csv')
