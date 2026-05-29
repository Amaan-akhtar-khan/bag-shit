def get_ope(y,a,b):
    while True:
        try:
            x = int(input(y))
            if x not in range(a,b):
                print('Invalid operation.')
                continue
            return x
        except ValueError:
            print('Enter a valid number.')

###################################################################################################################################################

def check_items():
    pass

def list_items():
    pass 

def no_items():
    pass 

def amend_items():
    pass
bag = ['Chota Apple','Bada Apple','Apple']

string = '''
What would u like to do with the bag pack.
1.Check Items 
2.List of items in the bag pack 
3.Number of items
4.Add or Remove items
5.Exit'''

while True:
    print(string)
    work = get_ope('Enter Your Choice:' , 1 , 6)

    if work == 1:
        pass 
    elif work == 5:
        break
