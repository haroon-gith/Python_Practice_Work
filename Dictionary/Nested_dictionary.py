Course = {
    'Php' : {'duration':'2 Months','Fees': 15000},
    'Python' : {'duration':'3 Months','Fees': 17000},
    'C++' : {'duration':'3 Months','Fees': 12000},
}

# print(Course)

# Course['Python'].pop('Fees')
# print(Course)

# k =Course.popitem()
# print(k)

# Course['C++'].update({'Fees':10000})
# print(Course)

# a=Course['C++'].get('duration')
# print(a)

# for k in Course['Python'].values():
#     print(k)
# for k in Course['Python'].keys():
#     print(k)

for a,b in Course.items():
    print(a,b)
Course = {
    'Php' : {'duration':'2 Months','Fees': 15000},
    'Python' : {'duration':'3 Months','Fees': 17000},
    'C++' : {'duration':'3 Months','Fees': 12000},
}

for course_name, details in Course.items():
    print(f"{course_name} - Duration: {details['duration']}, Fees: {details['Fees']}")
