




import time 

import random

names = ['John','Corey','Adam','Steve','Rick','Thomas']


majors = ['Math','Physics','Engineering','Arts','Biology','Bussniess']




def people_list(num_people):
       
       result = []
       
       for i in range(num_people):
              
              person = {
                     
                     'id':i,
                     
                     'name':random.choice(names),
                     
                     'major':random.choice(majors)
                     
                     
                     }

       result.append(person)
       
       return result



def people_generator(num_people):

       for i in range(num_people):
              
              person = {
                     
                     'id':i,
                     
                     'name':random.choice(names),
                     
                     'major':random.choice(majors)
                     
                     
                     }

       yield person







