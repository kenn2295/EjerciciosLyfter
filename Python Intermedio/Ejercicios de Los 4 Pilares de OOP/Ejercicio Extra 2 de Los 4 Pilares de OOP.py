from abc import ABC, abstractmethod

class User(ABC):
    
    @abstractmethod
    def get_role(self):
        pass

    @abstractmethod
    def has_permission(self,permission):
        pass

class AdminUser(User):
    
    def __init__(self,name):
        self.name = name
    
    def get_role(self):
        return "Admin"
    
    def has_permission(self, permission):
        return permission in ["create", "read", "update", "delete"]

class RegularUser(User):
    def __init__(self,name):
        self.name = name
    
    def get_role(self):
        return "Regular"
    
    def has_permission(self, permission):
        return permission in ["read"]
    
user1 = AdminUser("Kenneth")
print(f"Rol:{user1.get_role()}")
print(f"Name: {user1.name}")
print(f"create: {user1.has_permission('create')}")
print(f"Read: {user1.has_permission('read')}")
print(f"update: {user1.has_permission('update')}")
print(f"Delete: {user1.has_permission('delete')}")
print()

user2 = RegularUser("Sofia")
print(f"Rol: {user2.get_role()}")
print(f"Name: {user2.name}")
print(f"create: {user2.has_permission('create')}")
print(f"Read: {user2.has_permission('read')}")
print(f"update: {user2.has_permission('update')}")
print(f"Delete: {user2.has_permission('delete')}")