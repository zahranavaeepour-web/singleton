class Meta_Singleton(type):
    _instance = {}
    def __call__(cls,*args,**kwargs):
        if cls not in cls._instance :
            cls._instance[cls] = super().__call__(*args,**kwargs)
        return cls._instance
    
class Singleton(metaclass = Meta_Singleton):
    pass

s1 = Singleton()
s2 = Singleton()
print(id(s1))
print(id(s2))
print(s1 == s2)

