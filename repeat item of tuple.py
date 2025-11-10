num=(6,3,8,5,8,0,1,2,2,6)
s=tuple({a for a in num if num.count(a)>1})
print("Repeated items",s)
        
