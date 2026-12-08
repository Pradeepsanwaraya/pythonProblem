class Member:
    def __init__(self,name,phone,mid=None):
        self.mid=mid
        self.name=name
        self.phone=phone
    def __str__(self):
        return f"{self.mid} {self.name} {self.phone}"