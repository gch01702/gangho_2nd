# print("=" * 40)
# print("전AI 스마트 안전관제 시스템")
# print("=" * 40)
# print("시스템 시작 준비 완료")
# print("연결된 카메라: 4대")
# print("등록된 작업자: 12명")
# #안녕하세요
# #안녕비

# """
# 여러분은절대 안되요
# """

# # print("프로그램 종료")
# # print(2026)
# # worker_name = "김안전"
# # print(worker_name)

# # print("작업자: ", worker_name, "점수: ", 85)

# # # start_message.py
# # print("=" * 50)
# # print("비전AI 스마트 안전관제 시스템")
# # print("=" * 50)
# # print("-" * 30)
# # print(" - 시스템 버전: v1.0")
# # print(" - 시작 시각: 2026-04-30 09:00:00")
# # print(" - 연결된 카메라: 4대")
# # print(" - 등록 작업자: 12명")
# # print()
# # print("시스템 가동 중...")


# # print("김안전", "이작업", "박관리", sep="! ")
# # print("2026", "11", "30", sep="-")

# # print("처리중", end="")
# # print("...")

# # print("CAM01", "위험감지", sep="/")

# #csv파일
# print("CAM01", "위험감지","2026-11-30 10:00:00", sep=",")

# #날짜, 경로형식
# print(2026, 11, 30, sep="-")
# year = 2026
# print("logs", year, "event.csv", sep="/")

# #점진적, 탭 정렬
# status = "점검"
# print(status, end="")
# print("...")
# print("CAM01", "09:15", sep="\t")

# from cgi import print_arguments


# worker_name = "김안전"
# score = 75
# is_safe = True
# print(score)

# score = 80
# print(score)

# count = 0
# count = count + 1
# count = count + 2
# print(count)

# # worker_info.py
# worker_id = "W2026045"
# worker_name = "홍길동"
# worker_age = 35
# risk_score = 25
# is_active = True

# print(worker_id, worker_name, sep=" | ")

# # 재할당
# risk_score = 80
# print("점수:", risk_score)

#four_types.py
# worker_count = 12 #int
# average_score = 72.5 #float
# worker_name = "김강호" #str
# is_helmet_on = True #bool

# #연산차이 확인
# print(worker_count + 1)
# print(worker_name + " 작업자 ")
# print("평균점수", average_score)

# score = 75
# print(type(score))

# print(type(100))
# print(type("100"))
# age_text = input("나이: ")
# print(age_text, type(age_text))
# age = int(age_text)
# print(age + 5)

# s1 = int(input("1차: "))
# s2 = int(input("2차: "))
# print(f"평균: {(s1+s2)/2}")

# score = int(input("위험 점수 (0-100): "))

# percent = float(score)
# grade = score // 20       # 0-19→0급
# risk_text = "점수: " + str(score)

# a1 = int(input("작업자 1: "))
# a2 = int(input("작업자 2: "))
# print(f"평균: {(a1+a2)/2}, 최대: {max(a1,a2)}")

# from curses import A_ALTCHARSET


# print("hello")

# ppe = 30
# train = 25
# complain = 23
# bonus = 15
# order = 30

# total = ppe + train + complain + bonus + order
# print(total)

# print(total / 5)

# print(total / 500 * 100)

# weighted = ppe * 1.5 + train * 1.3 + complain + bonus + order
# print(weighted)

# print(f"최종점수: {weighted - 3 * 4}")

# score = 70

# print(score == 70)  # 70이 맞니?
# print(score != 70)  # 70이 아니니?
# print(score > 70)   # 70보다 크니?
# print(score < 70)   # 70보다 작니?
# print(score >= 70)  # 70 이상이니?
# print(score <= 70)  # 70 이하이니?


# DANGER = 70
# warn = 50
# safe = 30

# score = 70

# danger = score >= DANGER
# print(f"위험 기준 이상인가? {danger}")

# a = 20
# b = 30
# c = 70

# print(f"A와 B가 같니? {a == b}")
# print(f"B가 A보다 크니? {b > a}")
# print(f"A와 C가 다르니? {a != c}")
# print(f"A가 C보다 작니? {a < c}")
# print(f"B가 A 이상이니? {b >= a}")
# print(f"C가 A 이하이니? {c <= a}")

# from inspect import getclosurevars
# from ntpath import samefile

# helmet = True
# print(f"헬멧착용 {helmet}")
# vest = True
# print(f"안전조끼착용 {vest}")
# boots = True
# print(f"안전화착용 {boots}")

# score = 80
# hour = 15

# all_ppe = helmet and vest and boots
# print(f"모두 착용했는가 {all_ppe}")

# any_off = helmet or not vest or not boots
# print(f"착용하지 않은거 있냐? {all_ppe}")

# total = all_ppe and score < 80 and 12 <= hour <= 18
# print(f"종합적인판단: {total}")


# camera_id ="CAM03"

# print(camera_id[0])
# print(camera_id[1])
# print(camera_id[-1])
# print(camera_id[-2])
# print(len(camera_id))

# worker = "W2026045"

# print(worker[0])
# print(worker[-2])
# print(worker[1])
# print(worker[3])
# print(len(worker))

# worker_name = input("이름을 입력하세요")
# worker = len(worker_name)
# print(type(len(worker_name)))
# print(worker_name[len(worker_name) - 1])

# worker_id = "W2026045"
# print(worker_id[5:])
# print(worker_id[1:5])

# time ="2026-04-30 09:15:23"

# print(f"월: {time[5:7]}")
# print(f"일: {time[8:10]}")
# print(f"시각: {time[12:19]}")
# print(f"년도: {time[0:4]}")

# log = "[2026-04-30 09:15:23] k뉴딜비전"

# print(f"시각: {log[:21]}")
# print(f"메시지: {log[22:]}")
# print(f"마지막 4글자: {log[-5:]}")

# print(f"역순: {time[::-1]}")
# print(f"2글자씩: {time[::2]}")
# from os import name


# worker_id = "W2026045"
# print(worker_id[5:])
# print(worker_id[1:5])
# new_id = "X" + worker_id[1:]
# print(new_id)
# name = "abc"
# new_name = name.upper()
# print(name)
# print(new_name)

text = "          홍길동             "
print(f"[{text.strip()}]")
print(f"[{text.lstrip()}]")
print(f"[{text.rstrip()}]")

alert = "*******위험감지******"
print(alert.strip("*"))

raw = "             cam01               "
print(raw.strip().upper())
