

pi = 3.14159265


sentence = 'Pi is equal to {:.2f}'.format(pi)

'''
When we put {:} inside the placeholder, it indicates that we are doing formatting
'''

print('--> Sentence where pi is formatted to 2 number after decimal is:\n - {} \n'.
      format(sentence))


# using f-strings

sentence = f'Pi is equal to {pi:.2f}'

print(f'--> Using f-strings: {sentence} \n')