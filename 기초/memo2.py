########################################## class, init, 멤버변수 #######################################################
# 코드 예시
# class Unit:
#     def __init__(self, name, hp, damage): -> __init__ -> 파이썬에서 쓰이는 생성자
#         self.name = name ->name, hp, damage 가 클래스 내부의 멤버변수임
#         self.hp = hp
#         self.damage = damage
#         print("{0} 유닛이 생성 되었습니다.".format(self.name))
#         print("체력 {0}, 공격력 {1}".format(self.hp, self.damage))

# marine1 = Unit("마린", 40, 5)  -> unit 클래스 호출하고, name, hp, damage 작성
# marine2 = Unit("마린", 40, 5)  -> marine1 ,marine2 은 Unit이라는 클래스에 의해 생성된 객체라고 불리거나,
# tank = Unit("탱크", 150, 50)   -> Unit의 인스턴스라고 불림

# marine3 = Unit("마린") ->hp랑 damage가 빠져있으니 오류가 남 init함수에 정의된건 다 써야됨

# wraith1 = Unit("레이스", 80, 5)
# print("유닛이름 : {0}, 공격력 : {1}".format(wraith1.name , wraith1.damage))

# wraith2= Unit("두 번째 레이스", 80, 5)
# wraith2.clocking = True -> 클래스에는 없는 clocking이라는 변수를 외부에서 생성

# if wraith2.clocking == True:
#     print("{0}는 현재 클로킹 상태입니다.".format(wraith2.name))

# if wraith1.clocking == True: -> wraith1은 clocking이라는 멤버변수가 없으므로 오류

########################################## 메소드 #######################################################
# 코드 예시
# class Unit: -> class 안에서 정의된 함수인 __init__, attack, damaged 등이 메소드임 
#     def __init__(self, name, hp, damage): -> self는 나자신 이라는 뜻이고, 아직 잘 이해는 안됐는데, 여러개의 마린 중 마린1이 공격받을 때 마린2의 체력이 깎이면 안되니까
#         self.name = name                     그거를 방지해주는..? 아 몰라
#         self.hp = hp
#         self.damage = damage
#         print("{0} 유닛이 생성 되었습니다.".format(self.name))
#         print("체력 {0}, 공격력 {1}".format(self.hp, self.damage))

# class AttackUnit:
#      def __init__(self, name, hp, damage):
#         self.name = name
#         self.hp = hp
#         self.damage = damage

#      def attack(self,location):
#       print("{0} : {1} 방향으로 적군을 공격 합니다. [공격력: {2}".format(self.name , location , self.damage))
        

#      def damaged(self, damage):
#                 print("{0} : {1} 데미지를 입었습니다. ".format(self.name , damage))
#                 self.hp -=damage
#                 print("{0} : 현재 체력은 {1} 입니다.".format(self.name , self.hp))
#                 if self.hp <=0 :
#                     print("{0} : 파괴되었습니다.".format(self.name))


# firebat1 = AttackUnit("파이어뱃" , 50 , 16)
# firebat1.attack("5시")
# firebat1.damaged(25)
# firebat1.damaged(25)

########################################## 상속: 해당 클래스에 다른 클래스의 메소드를 상속받는것 #######################################################
# 예시코드
# class Unit:
#     def __init__(self, name, hp): -> 메딕같은 유닛은 공격을 안하므로 공격력이 없는 메소드로 수정
#         self.name = name
#         self.hp = hp

# class AttackUnit(Unit): -> Unit에 있는 메소드를 AttackUnit으로 상속
#      def __init__(self, name, hp, damage):
#         Unit.__init__(self, name, hp) -> __init__에 있는 멤버변수를 가져옴
#         self.damage = damage -> name과 hp는 __init__에 있으므로 __init__에 없는 damage만 self문 작성

########################################## 다중 상속: 하나의 (자식)클래스에 다른 (부모)클래스들의 메소드를 상속받는것 #######################################################
# class FlyableAttackUnit(AttackUnit,Flyable): -> FlyableAttackUnit(자식클래스)가 AttackUnit,Flyable(부모클래스) 에게 
#                                                 상속받음
#       def __init(self, name, hp, damage, flying_speed):
#            AttackUnit.__init__(self, name, hp, damage) -> 상속받은걸 self로 초기화 하는 과정
#            Flyable.__init__(self, flying_speed)

# valkyrie = FlyableAttackUnit("발키리", 200, 6, 5)
# valkyrie.fly(valkyrie.name,"3시")    

########################################## pass:일단 함수가 완성된척 넘기는거 #######################################################
# class BuildingUnit(Unit):
#      def __init__(self,name,hp,location): -> 실행은 되나 출력문이 없으므로 아무것도 안뜸
#           pass 

# supply_depot = BuildingUnit("서플라이 디폿", 500, "7시")

# def game_start():
#      print("[알림] 새로운 게임을 시작합니다.") -> 실행하면 해당 출력문만 나타남

# def game_over():
#      pass

# game_start()
# game_over()

########################################## super : __init__(self) 대신 쓸수있는거 = 다중상속에선 못씀 #######################################################

# class BuildingUnit(Unit):
#      def __init__(self,name,hp,location):
#           Unit.__init__(self,name,hp,0) -> super.__init__(name,hp,0): self 안써도됨
#           self.location = location

# class Unit:
#     def __init__(self):
#         print("Unit 생성자")

# class Flyable:
#     def __init__(self):
#         print("Flyable 생성자")

# class FlyableUnit(Flyable, Unit):
#     def __init__(self):
#     super().__init__() -> 114줄에서 Flyable하고 Unit을 다중 상속받았는데, super를 쓰면 Flyable생성자만 출력이됨
