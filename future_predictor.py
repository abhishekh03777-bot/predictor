import time , random
def run():
    n = input("👤 Name: ")
    g = input("🎯 Goal: ").lower()
    h = int(input("🔥 Daily Hours (1-10): "))
    c = int(input("📅 Consistency (1-10): "))
    year = int(input("🗓 Current Year: "))

    print("\n🔍 Scanning Future", end="")
    for _ in range(5):
        print(".", end="", flush=True)
        time.sleep(0.3)
    score = min(95, h * 5 + c * 5 + random.randint(0, 10))
    if "doctor" in g:
        role = "Doctor"
        t1, t2, t3 = "Medical Studies", "Clinical Training", "Patient Care"
    elif any(x in g for x in ["ias", "upsc", "civil"]):
        role = "IAS Officer"
        t1, t2, t3 = "UPSC Preparation", "Mock Tests", "Interview Stage"
    elif any(x in g for x in ["ai", "robot", "ml", "data"]):
        role = "AI/Data Scientist"
        t1, t2, t3 = "Learning Python & ML", "Building Projects", "Industry Experience"
    elif any(x in g for x in ["lawyer", "law"]):
        role = "Lawyer"
        t1, t2, t3 = "Law Studies", "Court Practice", "Legal Experience"
    elif any(x in g for x in ["business", "startup", "entrepreneur"]):
        role = "Entrepreneur"
        t1, t2, t3 = "Idea Building", "Startup Launch", "Scaling Business"
    else:
        role = g.title()
        t1, t2, t3 = "Learning", "Skill Building", "Real World Practice"
    print("\n\n" + "═" * 40)
    print("     🚀 FUTURE SELF SCANNER")
    print("═" * 40)
    print(f"\n👤 {n}")
    print(f"🎯 Future Role: {role}")
    print(f"\n📚 Skill Growth   [{'█' * h}{'░' * (10 - h)}] {h * 10}%")
    print(f"📅 Consistency    [{'█' * c}{'░' * (10 - c)}] {c * 10}%")
    print(f"🚀 Success Chance [{'█' * (score // 10)}{'░' * (10 - score // 10)}] {score}%")
    print("\n📈 FUTURE TIMELINE")
    print(f"{year} ▓ {t1}")
    print(f"{year + 1} ▓▓ {t2}")
    print(f"{year + 2} ▓▓▓ {t3}")
    print(f"{year + 4} ▓▓▓▓ {role}")
    print("\n⚠ Risk:", "Lack of Consistency" if c < 5 else "Overthinking")
    print("\n💡 Advice:", "Stay consistent daily." if c < 7 else "Build real projects.")
    print(f'\n📨 Message:\n"Dear {n}, your habits shape your future."')
    print("\n" + "═" * 40)
    print("✅ SCAN COMPLETE")
run()