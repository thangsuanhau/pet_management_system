from pet_manager import PetManager
from pet_display import display_pets

def main():
    pet_manager = PetManager()
    
    while True:
        print("\nAnyCompany Pet Society - Management System")
        print("1. Add new pet")
        print("2. List all pets")
        print("3. Mark pet as adopted")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ")
        
        if choice == "1":
            name = input("Enter pet name: ")
            species = input("Enter pet species (dog/cat/other): ")
            age = input("Enter pet age: ")
            pet_manager.add_pet(name, species, age)
            
        elif choice == "2":
            pets = pet_manager.get_all_pets()
            display_pets(pets)
            
        elif choice == "3":
            pet_id = input("Enter pet ID to mark as adopted: ")
            pet_manager.mark_as_adopted(pet_id)
            
        elif choice == "4":
            print("Thank you for using AnyCompany Pet Society Management System!")
            break
            
if __name__ == "__main__":
    main()
