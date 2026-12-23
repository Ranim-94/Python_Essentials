



# Function file


def perimeter_area_rect(length: float, width: float)--> int,int: 
       # length = 1, width = 1 are default values
       per = 2*(length + width)
       area = length * width
       # python allow us to return multiple return values
       '''
       These returned values are actually stacked in tuples
       and in the main, they are unpacked
       '''
       return per,area