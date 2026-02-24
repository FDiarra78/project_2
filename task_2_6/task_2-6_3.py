donor = input("Введите группу крови донора (I, II, III, IV): ").strip().upper()
recipient = input("Введите группу крови пациента (I, II, III, IV): ").strip().upper()

if donor == "I":
    print("Донор с группой I (0) может переливать кровь всем.")
elif donor == "II" and (recipient == "II" or recipient == "IV"):
    print("Кровь донора с группой II (A) совместима.")
elif donor == "III" and (recipient == "III" or recipient == "IV"):
    print("Кровь донора с группой III (B) совместима.")
elif donor == "IV" and recipient == "IV":
    print("Кровь донора с группой IV (AB) совместима только с IV группой.")
else:
    print("Переливание невозможно: несовместимые группы крови.")