class Employee:
    def __init__(self):
        print(f"Print Employee created in created")

    def __del__(self):
        print(f"Print Employee is Deleted")
object1=Employee()
