
from chatbot import OpsAssistChatbot

print("=" * 60)
print("🚀 OpsAssist AI")
print("Intelligent Operations Decision Support Assistant")
print("=" * 60)

bot = OpsAssistChatbot("data/operations_faq.csv")

while True:

    question = input("\nDescribe your business problem (type 'exit' to quit): ")

    if question.lower() == "exit":
        print("\nThank you for using OpsAssist AI.")
        break

    result = bot.get_answer(question)

    print("\n" + "=" * 60)

    print("🚨 Issue Type")
    print(result["issue_type"])

    print("\n🔥 Priority")
    print(result["priority"])

    print("\n📉 Business Impact")
    print(result["business_impact"])

    print("\n🔍 Root Cause")
    print(result["root_cause"])

    print("\n✅ Recommended Actions")
    print(result["recommendation"])

    print("\n📊 KPI to Monitor")
    print(result["kpis"])

    print("\n👥 Responsible Team")
    print(result["responsible_team"])

    print("\n📂 Category")
    print(result["category"])

    print("\n🎯 Confidence")
    print(f"{result['confidence']*100:.2f}%")

    print("=" * 60)