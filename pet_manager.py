from datetime import datetime

class PetManager:
    def __init__(self):
        self.pets = {}
        self.next_id = 1
    
    def add_pet(self, name, species, age):
        pet_id = str(self.next_id)
        self.pets[pet_id] = {
            'name': name,
            'species': species,
            'age': age,
            'adopted': False
        }
        self.next_id += 1
        print(f"Pet added successfully with ID: {pet_id}")
    
    def get_all_pets(self):
        return self.pets
    
    def mark_as_adopted(self, pet_id):
        if pet_id in self.pets:
            self.pets[pet_id]['adopted'] = True
            print(f"Pet {self.pets[pet_id]['name']} marked as adopted!")
        else:
            print("Pet ID not found!")