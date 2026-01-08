#Read the dictionary from the file
import os
print(os.listdir())

original_dictionary = {}

infile = open('input_dict.txt','r')
for line in infile:
    line = line.strip()
    if line:
        keys,values_string = line.split(':')
        values = [v.strip()for v in values_string.split(',')]
        original_dictionary [keys.strip()] = values

infile.close()

#invert the dictionary
inverted_dict = {}
for key, values in original_dictionary.items():
    for value in values:
        if value not in inverted_dict:
            inverted_dict[value] = []
        inverted_dict[value].append(key)

#write the inverted dictionary to a new file
outfile = open('inverted_dict.txt','w')
for values, keys in inverted_dict.items():
    outfile.write(values + ':' + ','.join(keys) +'\n')

outfile.close()