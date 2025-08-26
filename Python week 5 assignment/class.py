
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.__storage = storage  # private attribute (encapsulation)
    
    def get_storage(self):
        return self.__storage
    
    def set_storage(self, new_storage):
        if new_storage > 0:
            self.__storage = new_storage
        else:
            print("Storage must be positive!")
    
    def info(self):
        print(f"Smartphone: {self.brand} {self.model}, Storage: {self.__storage}GB")


# Subclass
class AndroidPhone(Smartphone):
    def __init__(self, brand, model, storage, android_version):
        super().__init__(brand, model, storage)
        self.android_version = android_version
    

    def info(self):
        print(f"📱 Android Phone: {self.brand} {self.model}, "
              f"Storage: {self.get_storage()}GB, Android {self.android_version}")


# Example usage
phone1 = Smartphone("Honor", "P 400", 256)
phone2 = AndroidPhone("Samsung", "Galaxy S23", 256, "13")

phone1.info()


phone2.set_storage(512)
phone2.info()
