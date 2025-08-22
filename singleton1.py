class DatabaseHandler :
    @classmethod
    def __new__(cls,*args,**kwargs):
        if not hasattr(cls,'instance'):
            cls.instance = super(*args,**kwargs)
        return cls.instance




if __name__ == '__main__':
    d1 = DatabaseHandler()
    d2 = DatabaseHandler()
    d3 = DatabaseHandler()

    print(id(d1))
    print(id(d2))
    print(id(d3))

    print(id(d1) == id(d2) == id(d3))
