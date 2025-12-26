from model.career_model import recommend_career

print("Enter your skills (1 = Yes, 0 = No)")

python = int(input("Python: "))
sql = int(input("SQL: "))
ml = int(input("Machine Learning: "))
web = int(input("Web Development: "))
communication = int(input("Communication: "))

user_input = [python, sql, ml, web, communication]

result = recommend_career(user_input)

print("\nRecommended Careers:")
for r in result:
    print("-", r)
