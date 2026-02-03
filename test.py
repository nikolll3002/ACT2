import os
from dotenv import load_dotenv

load_dotenv()  # loads .env file

port = os.getenv("PORT")
member_one = os.getenv("MEMBER_ONE")
member_two = os.getenv("MEMBER_TWO")
member_three = os.getenv("MEMBER_THREE")

print(port)
print(member_one)
print(member_two)
print(member_three)
