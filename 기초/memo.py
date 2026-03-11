##################리스트##### : 리스트니까 대괄호 이용

# subway = [100,200,300]
# print(subway)

# subway = ["김동준", "유재석", "조세호"]
# print(subway)
# ->기본구조

# 유재석의 인덱스 번호
# print(subway.index("유재석"))

# 뒤에 하하 추가
# subway.append("하하")
# print(subway)

# #정형돈을 김동준, 유재석 사이에 넣기
# subway.insert(1,"정형돈")
# print(subway)

# 뒤에 있는 사람 빼기
# subway.pop()
# print(subway)

# 같은 이름의 사람이 몇명있는지 확인
# subway.append("유재석")
# print(subway)
# print(subway.count("유재석"))

# 정렬
# num_list=[5,3,4,1,2]
# num_list.sort()
# print(num_list)

# 순서 뒤집기
# num_list.reverse()
# print(num_list)

# 모두 지우기
# num_list.clear()
# print(num_list)

# mix_list=["조세호",1,True]

# 리스트 확장
# num_list.extend(mix_list)
# print(num_list)

##################사전##################

# 기본구조 : 변수 = {키1:값1 ,키2:값2 , }

# cabinet = {3:"유재석" , 100:"김동준"}

# 2가지 출력 방식 존재
# print(cabinet[3])
# print(cabinet.get(3))

# 2가지 출력 방식의 차이점
# print(cabinet[5]) :오류가 나면 프로그램 종료
# print(cabinet.get(5)) :오류가 나도 프로그램 계속 실행

# print(cabinet.get(5, "사용가능")) :키가 존재하면 값을 갖고오고, 아니면 객체 출력

# 있는지 없는지 확인 : true or false
# print(3 in cabinet)
# print(5 in cabinet)

# 키 변경 및 추가
# cabinet[3] = "김종국"
# cabinet["200"] = "조세호"
# print(cabinet)

# 키 삭제
# del cabinet[3]
# print(cabinet)

# key만 출력
# print(cabinet.keys())

# value만 출력
# print(cabinet.values())

# key, value 쌍으로 출력
# print(cabinet.items())

# 삭제
# cabinet.clear()
# print(cabinet)

##########################################튜플########################################## : 리스트보다 기능은 별로 없지만(추가,삭제 불가능), 단순함. 

# name = "김종국"
# age = 20
# hobby = "코딩"
# print(name,age,hobby) -> 해당 문장을 튜플을 이용하면

# (name, age, hobby) = "김종국", 20, "코딩"
# print(name, age, hobby) :로 짧게 표현 가능

##################세트(set): 집합########################################### : 중복하고 순서가 x , 집합이니까 중괄호 이용
# my_set = {1,2,3,3,3}
# print(my_set) : 1,2,3만 출력(중복x)

# java = {"유재석", "김동준", "우성현"}
# C = set(["김종국", "유재석"])

# 교집합 : java, C 둘다 가능한 사람
# print(java & C)
# print(java.intersection(C))

# 합집합 : java나 C 둘중 하나 가능한 사람
# print(java | C)
# print(java.union(C))

# 차집합 : java는 가능한데, C는 못함
# print(java - C)
# print(java.difference(C))

# java에 추가
# java.add("김종국")
# print(java)

# java에 삭제
# java.remove("김종국")
# print(java)

##################자료구조 변경 : set <-> tuple <-> list ####################################################

# menu = {"커피" , "우유" , "주스"} :set
# print(menu , type(menu)) : menu 와 자료형 표시

# menu = list(menu) : list 로 변경
# print(menu, type(menu))

# menu = tuple(menu) : tuple 로 변경
# print(menu, type(menu))

################################################## if #######################################################
# 기본형식:
# if 조건1 == 변수1 or 조건== 변수2 :
# print(조건)
# elif 조건2 == 변수4:
# print(조건2)
# else:
# print(조건 이외)

# input() :입력문

################################################## for ###############################################
#for 변수 in 범위:
#print("{}".format(변수))

########################################## 함수 #######################################################

# def 함수명():
#     print("~~~")
# -> 함수 생성법

#                                             예시 코드1
# def deposit(balance,money):
#     print("입금이 완료되었습니다. 잔액은 {0} 원입니다.".format(money+balance))
#     return money+balance

# def withdraw(balance,money):
#     if balance > money:
#         print("출금이 완료되었습니다. 잔액은 {} 원입니다.".format(balance-money))
#         return balance-money
#     else:
#         print("출금이 완료되지 않았습니다. 잔액은 {} 원입니다.".format(balance))

# def withdraw_night(balance,money):
#     commision = 100
#     return commision, balance - money - commision        
    
# balance = 0
# balance = deposit(balance,1000)
# # balance = withdraw(balance,500)
# commision, balance = withdraw_night(balance, 500)
# print("수수료는 {0} 원이며, 잔액은 {1} 원입니다.".format(commision,balance))

#                                             예시 코드2
# def profile (name,age=값,main_lang): -> 변수에 값을 넣으면 출력문에서 해당값이 고정으로 출력됨
#     profile("이름 : {0}\t나이 : {1}\t주 사용언어 : {2}".format(name,age,main_lang))

#     profile("유재석", 20 , "파이썬")
#     profile("김태호", 25 , "자바")

#                                             예시 코드3

# def profile (name, age, *language): -> 가변인수로 각각의 다른 갯수의 변수들을 출력
#     print("이름 : {0}\t나이 : {1}\t".format(name, age), end=" ")
#     for lang in language:
#         print(lang, end=" ")
#     print()    

# profile("김동준", 20 ,"Python","C++","C","flutter")
# profile("김김김", 21 ,"C", "", "")j

#                                             예시 코드4

# gun = 10 # 전역변수

# def checkpoint(soldiers):
#     # gun = 20 -> 지역변수: 함수를 호출한 문장=checkpoint(2)에서만 반응, 나머지 출력은 gun을 10으로 인지
#     global gun #전역변수 : 함수 밖에 있는 변수도 사용
#     gun = gun -soldiers
#     print("남은 총자루 {0}".format(gun))
# def checkpoint_ret(gun,soldiers):
#     gun = gun - soldiers
#     print("[함수 내] 남은 총 : {0}".format(gun))
#     return gun ->함수에서 계산을 마치고 return해줌으로써 다시 밖에다가 값을 사용가능

# print("전체 총 : {0}".format(gun))
# # checkpoint(2)
# gun = checkpoint_ret(gun, 2) -> 1.함수에다가 gun=10, soldier = 2 를 삽입
# print("남은 총 : {0}".format(gun))    

########################################## 표준입출력 #######################################################
# end = "" : 해당 줄에 있는 문장을 다음줄에 있는 문장과 한줄로 연결 (원래는 2줄이 될 문장이 1줄이 됨)
# sep = "" : 해당 줄에 있는 출력문들 사이에 값을 삽입
# ljust() : 왼쪽 정렬, rjust() : 오른쪽 정렬
# zfill() :해당자릿수까지 공백공간을 0으로 변환 
# input으로 받는 값들은 기본적으로 문자열(str)임

# 왼쪽,오른쪽 정렬 예시 코드
# for subject, score in scores.items():
    # print(subject,score)
    # print(subject.ljust(8), str(score).rjust(4), sep=":")

# zfill 예시 코드
# for num in range(1,21):
#     print("대기번호: " + str(num).zfill(2)) -> zfill()

########################################## 파일입출력 #######################################################   
# 입력, 추가, 전체 읽기, 한줄읽기:

# score_file = open("score.txt", "w", encoding="utf8") : open(파일명, 기능, 인코딩)
# score_file.write("수학 : 100\n") or print("수학 : 100", file=score_file) : 둘다 됨
# score_file.close()

# score_file = open("score.txt", "a", encoding="utf8")
# print("통합과학 : 0", file=score_file) : 마찬가지로 score_file.write() 도 적용가능
# score_file.close()

# score_file = open("score.txt", "r", encoding="utf8")
# print(score_file.read()) : print를 안붙히면 출력화면에 안뜸
# score_file.close()

# score_file = open("score.txt", "r", encoding="utf8")
# print(score_file.readline()) :readline() 은 한줄 출력을 하는 함수
# score_file.close()

# while 무한루프 이용해서 파일 읽기:
# score_file= open("score.txt", "r", encoding = "utf-8") 
# while True:
#     line = score_file.readline()
#     if not line:
#         break
#     print(line, end = "")

# score_file.close()

# 라스트 이용해서 파일 읽기:
# score_file= open("score.txt", "r", encoding = "utf-8") 
# lines = score_file.readlines()
# for line in lines:
#     print(line, end="")
 
# score_file.close()

########################################## pickle #######################################################
# 파일로부터 데이터를 삽입하거나 빼오기 편하기 위한 라이브러리

# 예시코드1
# import pickle -> 필수 선언문
# profile_file = open("profile.pickle", "wb") -> 피클 파일 생성, b(binary)를 선언해야되고, 인코딩은 안적음
# profile = {"이름":"박명수", "나이":30, "취미":["축구","골프","코딩"]} ->피클 파일에 넣을 데이터
# print(profile)
# pickle.dump(profile,profile_file) -> 피클 파일에 데이터 삽입
# profile_file.close()

# 예시코드2
# profile_file = open("profile.pickle", "rb")
# profile = pickle.load(profile_file) ->profile_file을 읽음
# print(profile)
# profile_file.close()

########################################## with #######################################################
# pick 예시코드
# import pickle

# with open("profile.pickle", "rb") as pro: -> pro에 저장 
#     print(pickle.load(pro)) -> 데이터가 저장된 pro를 출력


# 쓰기,읽기 예시코드
# with open("mobilio.txt","w", encoding="utf8") as mobilio_file: 
#     print(mobilio_file.write("모빌리오 화이팅!"))
   
 
# with open("mobilio.txt", "r", encoding="utf8") as mobilio_file:
#         print(mobilio_file.read())


