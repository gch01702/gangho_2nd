# score = 85
# if score >= 70:
#     print("위험점수")

# if score == 85:
#     print("85점")
# 목표: if-else로 점수를 두 그룹(안전/위험)으로 분류한다

# # (1) 단순 분류y

# score = int(input("위험 점수: "))

# if score >= 70:

#  status = "위험"

# else:

#  status = "안전"

# # (2) 메시지도 변수에 담기

# if score >= 70:

#  action = "즉시 조치 필요"

# else:

#  action = "조치 필요없음"

# print(f"[{status}] 점수 {score} - {action}")

# (3) PPE 착용 분기

# has_helmet = input("헬멧 착용? (y/n): ") == "y"

# if score >= 70:

#  print("헬멧 착용 - 진입 허용")

# else:

#  print("헬멧 미착용 - 진입 차단")

# 목표: if-elif-else로 점수를 등급으로 분류하고 등급별 조치를 정한다

# score = int(input("위험 점수: "))

# # (1) 등급 분류 : 큰 기준부터 차례로
# if score >= 90:
#     grade = "매우위험"
# elif score >= 80:
#     grade = "위험"
# elif score >= 70:
#     grade = "주의"
# else:
#     grade = "정상"

# # (2) 등급별 조치
# if grade == "매우위험":
#     action = "작업 중지, 현장 대피"
# elif grade == "주의":
#     action = "관리자 즉시 확인"
# elif grade == "주의":
#     action = "감시 강화"
# else:
#     action = "정상 운영"

# print(f"{score}점 → {grade} / {action}")
# # 경계값 69, 70, 71, 49, 50, 89, 90 을 넣어 보고 결과를 적어 보자

# 목표: 연쇄 비교와 조건 변수로 작업 시간이 적절한지 검증한다

# hour = int(input("시각 (0-23): "))

# # (1) 시간대 분류 : 조건을 이름 있는 변수에 담기
# in_main = 9 <= hour < 18
# in_overtime = 18 <= hour < 22

# if in_main:
#     print("정규 작업")
# elif in_overtime:
#     print("연장 근무")
# else:
#     print("야간/심야")

# # (2) 점수와 함께 검증 : 야간에는 기준을 더 엄격하게
# score = int(input("위험 점수: "))
# if not in_main and score >= 50:
#     print("근무 시간 외 + 주의 이상 → 작업 보류")
# else:
#     print("작업 가능")

# 목표: 3가지 PPE 착용 여부를 and / or / not 으로 검사한다

# # y를 입력하면 True, 그 외는 False
# h = input("헬멧? (y/n): ").lower() == "y"
# v = input("조끼? (y/n): ").lower() == "y"
# m = input("마스크? (y/n): ").lower() == "y"

# # (1) 모두 착용
# if h and v and m:
#     print("✓ 모든 PPE 착용 - 진입 허용")
# # (2) 하나라도 미착용
# elif not h or not v or not m:
#     print("✗ 미착용 항목 있음 - 진입 차단")

# # (3) 착용 개수 세기 : True는 1, False는 0으로 계산된다
# count = h + v + m
# print(f"착용 {count}/3")
# if count == 0:
#     print("PPE 전혀 없음")

# from os import name


# allowed = ["김안전", "이작업", "박관리"]
# name = input("이름: ").strip()

# if name in allowed:
#     print("진입 허용")
# else:
#     print("진입 차단")

# log = "09:30 CAM01 화재 의심"
# if "화재" in log:
#     print("화재 의심")

# 목표: in 연산자로 작업자 명단·제한 구역·위반 키워드를 검사한다

# allowed = ["김안전", "이작업", "박관리"]
# restricted = ["A동 옥상", "고압설비실"]

# name = input("이름: ").strip()
# zone = input("구역: ").strip()

# (1)(2) 명단과 구역 검사
# if name not in allowed:
#     print("✗ 미등록 작업자")
# elif zone in restricted:
#     print(f"⚠️ {zone}은 제한 구역 - 별도 허가 필요")
# else:
#     print(f"✓ {name}님 {zone} 진입 허용")

# # (3) 위반 키워드 탐지
# memo = input("현장 메모: ")
# if "화재" in memo or "누출" in memo:
#     print("🚨 긴급 키워드 감지")

# score = 82
# has_helmet = True

# status = "위험" if score >= 70 else "안전"
# mark = "V" if has_helmet else "X"

# print(status)
# print(mark)

# # 목표: 조건부 표현식으로 if-else를 한 줄로 줄인다

# score = int(input("점수:"))
# has_helmet = True

# # (1) 단순 변환
# status = "위험" if score >= 70 else "정상"
# print(f"상태: {status}")

# # (2) f-string 안에서
# print(f"헬멧: {'✓' if has_helmet else '✗'}")

# # (3) 1단까지만! 3갈래 이상은 if-elif 가 읽기 쉽다
# level = "높음" if score >= 70 else "낮음"
# print(f"위험도 {level}")

# 목표: 입력을 비었는지 → 형식 → 범위 순서로 검사한다

# (1) 이름 검증
# name = input("이름: ").strip()
# if not name:
#     print("⚠️ 비어 있음")
# elif len(name) > 10:
#     print(f"⚠️ 너무 김 ({len(name)}자)")
# elif len(name) < 2:
#     print("⚠️ 너무 짧음")
# else:
#     print(f"✓ '{name}' 등록 가능")

# # (2) 카메라 ID 검증 : CAM 으로 시작하는가
# cam = input("카메라 ID: ").strip().upper()
# if cam.startswith("CAM"):
#     print(f"✓ {cam} 확인")
# else:
#     print("⚠️ CAM으로 시작해야 함")

# # (3) 점수 범위 검증
# score = int(input("점수 (0-100): "))
# if 0<=score<=100:
#     print("✓ 정상 범위")
# else:
#     print("⚠️ 범위 밖 입력")

# name = input("이름: ").strip()
# has_id = input("출입증? ") == "y"
# hour = int(input("시각: "))

# allowed = ["김안전", "이작업", "박관리"]
# denial = ""
# if name not in allowed: denial = "미등록"
# elif not has_id: denial = "출입증 없음"
# elif not (6 <= hour < 10): denial = "근무시간아님"

# print("x" + denial if denial else "허가")

# score = int(input("점수: "))

# if score >= 90: grade, icon = "매우위험", "🚨"
# elif score >= 70: grade, icon = "위험", "★"
# elif score >= 50: grade, icon = "주의", "⚠"
# else: grade, icon = "정상", "✓"        

# print(f"{icon} {grade} ({score}점)")

# grade = input("등급 (A/B/C/D/F): ").upper()

# match grade:
#     case "A" | "B":
#         print("우수")
#     case "C":
#         print("보통")
#     case "D" | "F":
#         print("개선 필요")
#     case _:
#         print("미정")

# food = input("먹고 싶은 음식: ")

# match food:
#     case "치킨" | "피자":
#         print("맛있겠다")
#     case "라면":
#         print("돈 아끼자")
#     case "샐러드":
#         print("다이어트 중")
#     case _:
#         print("그냥 굶자")

# hour = int(input("시각: (0-23):"))
# helmet = input("헬멧? (y/n)") == "y"
# risk = int(input("위험 점수: "))

# if 9<= hour <18:
#     factor = 1.0
# elif 19<= hour <22:
#     factor = 1.2
# else:
#     factor = 1.5

# adjusted = risk * factor

# if not helmet:
#     print("거부: 헬멧미착용")
# elif adjusted >= 80:
#     print(f"거부: 보정 점수 {adjusted:.1f}")
# elif adjusted >= 60:
#     print(f"조건부허가: 감독자 동행 ({adjusted:.1f})")
# else:
#     print(f"허가 ({adjusted:.1f})")


# name = input("이름: ").strip()
# hour = int(input("시각: "))
# has_id_card = input(f"출입증? (예/아니오)") == "예"
# helmet = input("헬멧? (예/아니오)") == "예"
# vest = input("조끼?  (예/아니오)") == "예"
# risk_score = int(input("위험 점수: "))

# allowed = ["김안전", "이작업", "박관리"]

# denial = None

# if name not in allowed:
#     denial = "미등록"
# elif not (6 <= hour < 20):
#     denial = "야간 출입 금지"
# elif not has_id_card:
#     denial = "출입증 없음"
# elif not (helmet):
#     denial = "헬멧 미착용"
# elif not (vest):
#     denial = "조끼 미착용"
# elif risk_score >= 80:
#     denial = "위험합니다"
# if denial is None:
#     print("출입 가능")
# else:
#     print(f"출입 거부: {denial}")

name = input("작업자 이름: ").strip()
helmet = input("안전모 착용? (y/n): ").strip().lower() == "y"
zone = input("작업 구역: ").strip()
hour = int(input("시각: "))
score = int(input("위험 점수: "))

high_zones = ["고소작업장", "크레인 하부"]

status = "주간" if 9 <= hour < 18 else "야간"

if not name:
    print("⚠ 이름 없음")
elif score >= 80:
    print("🚨 위험 점수 초과 - 진입 금지")
elif not helmet and zone in high_zones:
    print(f"🚨 {name} 고위험 구역 미착용")
elif not helmet:
    print("⚠ 안전모부터 쓰세요")
else:
    print(f"✅ {name} 진입 허용")

print(f"근무 상태: {status}")

