import time, random
def run():
    n=input("👤 Name: ")
    g=input("🎯 Goal: ").lower()
    h=int(input("🔥 Daily Hours (1-10): "))
    c=int(input("📅 Consistency (1-10): "))

    print("\n🔍 Scanning Future", end="")
    for i in range(5):
        print(".", end="", flush=True)
        time.sleep(0.3)
    score=min(95,h*5+c*5+random.randint(0,10))

    if "ai" in g or "robot" in g: role="AI Innovator"
    elif "data" in g: role="Data Scientist"
    elif "doctor" in g: role="Doctor"
    elif "lawyer" in g: role="Lawyer"
    elif "ias" in g or "upsc" in g: role="IAS Officer"
    elif "business" in g or "startup" in g: role="Entrepreneur"
    else: role=g.title()
    print("\n\n"+"═"*40)
    print("     🚀 FUTURE SELF SCANNER")
    print("═"*40)
    print(f"\n👤 {n}")
    print(f"🎯 Future Role: {role}")

    print(f"\n📚 Skill Growth   [{'█'*h}{'░'*(10-h)}] {h*10}%")
    print(f"📅 Consistency    [{'█'*c}{'░'*(10-c)}] {c*10}%")
    print(f"🚀 Success Chance [{'█'*(score//10)}{'░'*(10-score//10)}] {score}%")
    print("\n📈 FUTURE TIMELINE")
    print("2026 ▓ Learning")
    print("2027 ▓▓ Building Skills")
    print("2028 ▓▓▓ Real Projects")
    print("2029 ▓▓▓▓ Career Growth")
    print(f"2030 ▓▓▓▓▓ {role}")

    print("\n⚠ Biggest Risk:",
          "Lack of Consistency" if c<5 else "Overthinking")
    print("\n💡 Advice:",
          "Stay consistent daily." if c<7
          else "Keep building real projects.")

    print(f'\n📨 Future Message:\n"Dear {n}, your habits shaped your future. Keep moving forward."')

    print("\n"+"═"*40)
    print("✅ SCAN COMPLETE")
    print("═"*40)

run()