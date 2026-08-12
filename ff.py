class Person:
    def __init__(self, name, hp):
        self.name = name
        self.__hp = hp

    def show(self):
        print("Name:", self.name, "HP:", self.__hp)

    def damage(self, damage):
        self.__hp -= damage

    def heal(self, amount):
        self.__hp += amount

    def is_alive(self):
        if self.__hp > 0:
            return True
        return False
    
    def take_damage(self, damage):
        self.__hp -= damage
        if self.__hp < 0:
            self.__hp = 0   
        print(f"{self.name} получил {damage} урона! Текущее HP: {self.__hp}")

    def get_hp(self):
        return self.__hp

    def set_hp(self, value):
        if value < 0:
            self.__hp = 0
        else:
            self.__hp = value

person = Person("Alex", 100)
person.damage(30)
person.show()
person.heal(20)
person.take_damage(50)
print(person.is_alive())
person.show()
print(person.get_hp())        # должно показать текущее hp

person.set_hp(-30)            # должно поставить 0
print(person.get_hp())

person.set_hp(85)
print(person.get_hp())

class Enemy(Person):
    def __init__(self,name,hp):
        super().__init__(name, hp)

    def attack(self):
        print("Враг атакует")
class Warrior(Person):
    def __init__(self, name, hp, strenght):
        super().__init__(name, hp)
        self.strenght = strenght

    def power_attack(self,e):
        damage = self.strenght * 2
        e.take_damage(damage)
        print(f"{self.name} нанёс мощный удар на {damage} урона!")

    def attack(self):
        print("Воин аттакует мощно")

  
enemy = Enemy("Гоблин", 60)
warrior = Warrior("Артур", 100, 20)
warrior.attack()
enemy.attack()
characters = [enemy, warrior]
for i in characters:
    i.attack()

