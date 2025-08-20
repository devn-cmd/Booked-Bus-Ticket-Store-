Category=['Student', 'Senior', 'General']
def select_category():
    print('available categories are:')
    for i in Category:
        print(i)
    cat=input("enter your category :")
    if cat in Category:
        return cat
    else:
        print("enter a valid category")
        return None
