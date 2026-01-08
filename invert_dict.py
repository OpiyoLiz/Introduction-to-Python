def invert_dict(d):
    inverted = {}
    for student, courses in d.items():
        for course in courses:
            if course not in inverted:
                inverted[course] = []
            inverted[course].append(student)
            

    return inverted

d = {
    'student A':['UNIV1101', 'UNIV1001','UNIV2202'],
    'student B':['UNIV2204','UNIV1001','UNIV2202'],
}
#import pprint
from pprint import pprint
pprint(invert_dict(d))