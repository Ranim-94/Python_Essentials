



pi = 3.14159265


sentence = 'Pi is equal to {:.2f}'.format(pi)

'''
When we put {:} inside the placeholder, it indicates that we are doing formatting
'''

print('--> Sentence where pi is formatted to 2 number after decimal is:\n - {} \n'.
      format(sentence))


'''
Separating large numbers by , to make it more readable
'''

sentence = '1 MB is equal to {:,} bytes'.format(1000**2)

print('--> {} \n'.format(sentence))