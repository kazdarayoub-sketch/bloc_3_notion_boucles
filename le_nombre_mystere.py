secret = 37
x = 0
nomber= int(input("entrer un nombre " ))
while nomber!=secret :
    
    if nomber<secret :
        print(" le nomber trop petite")    
    elif nomber>secret :
        print(" le nomber trop grand")
    
    nomber=int(input("entrer un nombre " ))
    x+=1
print(" bravo , trouvr ", x , "essais")

