from random import * # 난수에 대한 랜덤 함수 선언

class Unit: #Unit 클래스 선언
    def __init__(self, name, hp, speed): #__init__이라는 생성자로 멤버변수들 선언
        self.name = name #멤버변수들 self로 초기화
        self.hp = hp
        self.speed = speed
        print("{0} 유닛이 생성되었습니다.".format(name))

    def move(self, location): # move라는 메소드와 location이라는 멤버변수 선언
         print("{0} : {1} 방향으로 이동합니다. [속도 {2}]".format(self.name , location , self.speed)) # name과 speed는 외부에 있으므로 self붙이기

    def damaged(self, damage): # damaged라는 메소드와 damage이라는 멤버변수 선언
                print("{0} : {1} 데미지를 입었습니다. ".format(self.name , damage))
                self.hp -=damage # 기존 hp에서 damage만큼 깎임
                print("{0} : 현재 체력은 {1} 입니다.".format(self.name , self.hp)) # 남은 체력
                if self.hp <=0 : # hp가 0보다 작으면
                    print("{0} : 파괴되었습니다.".format(self.name)) # 유닛 파괴

class AttackUnit(Unit): #AttackUnit 라는 클래스가 Unit에게 상속을 받음
     def __init__(self, name, hp, speed, damage):
        Unit.__init__(self , name , hp , speed) # Unit에 있는 멤버변수들을 상속받음.
        self.damage = damage # Unit에 있는 멤버변수를 사용하는것이므로 name,hp,speed는 초기화를 안하고, Unit에 없는 damage만 초기화

     def attack(self,location):
         print("{0} : {1} 방향으로 적군을 공격 합니다. [공격력: {2}".format(self.name , location , self.damage))


class Marine(AttackUnit): #Marine 이라는 클래스가 AttackUnit에게 상속받음
     def __init__(self): #이하생략
          AttackUnit.__init__(self, "마린",40,1,5)

     def stimpack(self):
          if self.hp > 10: #stimpack이 hp가 10보다 크면 사용 가능
               self.hp -= 10 #동시에 기존 hp에서 10을 깎음
               print("{0} : 스팀팩을 사용합니다. (HP 10 감소)".format(self.name))
          else: #hp가 10보다 작으면 사용못함
               print("{0} : 체력이 부족하여 스팀팩을 사용하지 않습니다.".format(self.name))  

class Tank(AttackUnit): #상속ㅇㅇㅇㅇ
     seize_developed = False #초기에는 시즈모드개발이 안돼있음.

     def __init__(self): 
          AttackUnit.__init__(self, "탱크", 150, 1, 35)
          self.seize_mode = False #시즈모드를 안한상태라는 가정으로 시작

     def set_seize_mode(self): #시즈모드 실행과 해체에 대한 메소드
          if Tank.seize_developed == False: #시즈모드 개발이 안돼있으면 기존상태로 return
               return

          if self.seize_mode == False: #시즈모드가 안돼있을때
               print("{0} : 시즈모드로 전환합니다.".format(self.name))
               self.damage *= 2 #데미지가 2배로 됨
               self.seize_mode = True #시즈모드로 된다는 뜻

          else: #시즈모드가 돼있을때
               print("{0} : 시즈모드를 해제합니다.".format(self.name))
               self.damage /= 2 #데미지가 반토막됨
               self.seize_mode = False #시즈모드가 해체 된다는 뜻

# 공격 x 공중유닛 클래스
class Flyable:
     def __init__(self, flying_speed):
          self.flying_speed = flying_speed

     def fly(self, name, location):
        print("{0} : {1} 방향으로 날아갑니다. [속도 {2}]".format(name, location, self.flying_speed))


# 공격 o 공중유닛 클래스
class FlyableAttackUnit(AttackUnit,Flyable): # ->FlyableAttackUnit(자식클래스)가 AttackUnit,Flyable(부모클래스) 에게 상속받음 -> 다중상속
                                             
      def __init__(self, name, hp, damage, flying_speed):
           AttackUnit.__init__(self, name, hp, 0 ,damage) # 지상 스피드 0
           Flyable.__init__(self, flying_speed)

      def move(self,location):
                self.fly(self.name, location)

class wraith(FlyableAttackUnit):
     def __init__(self):
          FlyableAttackUnit.__init__(self, "레이스", 80, 20, 5)
          self.clocked = False #클로킹 안돼있는 상태

     def clocking(self):
          if self.clocked == True: #클로킹 모드가 돼있으면
               print("{0} : 클로킹 모드를 해제합니다.".format(self.name))
               self.clocked = False #클로킹 모드 해제
          else: #클로킹 모드가 안돼있으면
               print("{0} : 클로킹 모드를 설정합니다.".format(self.name))
               self.clocked = True #클로킹 모드 설정

def game_start(): #게임 시작할 때
     print("[알림] 새로운 게임을 시작합니다.")

def game_over(): #게임 끝날 때
     print("Player : gg")
     print("[Player] 님이 게임에서 퇴장하셨습니다.")

game_start() # 게임시작

m1 = Marine() #마린 3개 생성
m2 = Marine()
m3 = Marine()

t1 = Tank() #탱크 2개 생성
t2 = Tank()

w1 = wraith() #레이스 1개 생성

attack_units = [] #attack_units 라는 배열구조에 각각의 객체들을 집어넣기
attack_units.append(m1)
attack_units.append(m2)
attack_units.append(m3)
attack_units.append(t1)
attack_units.append(t2)
attack_units.append(w1)

for unit in attack_units: #move함수로 유닛들을 1시로 이동
     unit.move("1시")

Tank.seize_developed = True #시즈모드 개발 완료
print("[알림] 탱크 시즈 모드 개발이 완료되었습니다.")

for unit in attack_units: # 각 유닛들의 스킬 발동
     if isinstance(unit, Marine): 
          unit.stimpack()
     elif isinstance(unit, Tank):
          unit.set_seize_mode()
     elif isinstance(unit, wraith):
          unit.clocking()

for unit in attack_units: #유닛들이 1시로 공격
     unit.attack("1시")

for unit in attack_units: #각 유닛들에게 데미지를 랜덤하게 입힘
     unit.damaged(randint(5,21))

game_over()






               

     


