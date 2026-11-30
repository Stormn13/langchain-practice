from model import model, g_model
from typing import TypedDict

class Review(TypedDict):
    summary: str
    sentiment: str

stu_model = g_model.with_structured_output(Review) #type: ignore



result = stu_model.invoke("the hardware is great, but the software feels bloated. There are too many pre-installed apps that i can't remove. Also the UI looks outdated compared to other brands. Hoping for a sowftware update to fix this.")

print(result['summary']) #type: ignore
print(result['sentiment']) #type: ignore