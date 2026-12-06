visit_reasons = {
    1: "Consultation",
    2: "Emergency consultation",
    3: "Follow-up consultation",}

clinic_services = {
    "1": {"service": "Consultation", "fee": 200.0},
    "2": {"service": "Emergency consultation", "fee": 300.0},
    "3": {"service": "Follow-up consultation", "fee": 150.0},}


def find_person(patients, pid):
    for person in patients:
        if person["id"] == pid:
            return person
    return None


# التحقق من البيانات وتسجيل الشخص
def register_patient(patients):
    print("\n--- Register Patient ---")

    # التحقق من id
    while True:
        pid = input("Patient ID: ").strip()
        if not pid:
            print("ID cannot be empty.")
        elif find_person(patients, pid) is not None:
            print("This ID already exists.")
        else:
            break

    # التحقق من الاسم
    while True:
        name = input("Patient name: ").strip()
        if not name:
            print("Name cannot be empty.")
        else:
            break

    # التحقق من العمر
    while True:
        try:
            age = int(input("Age: ").strip())
            if age < 0:
                print("Age cannot be negative.")
            else:
                break
        except ValueError:
            print("Enter a valid number for age.")

    # اختيار سبب الزيارة
    print("\n1. Consultation")
    print("2. Emergency consultation")
    print("3. Follow-up consultation")

    while True:
        try:
            r_choice = int(input("Choose reason (1-3): ").strip())
            if r_choice in visit_reasons:
                reason = visit_reasons[r_choice]
                break
            print("Choose 1, 2, or 3.")
        except ValueError:
            print("Enter a valid number.")

    person = {
        "id": pid,
        "name": name,
        "age": age,
        "reason": reason,}
    patients.append(person)
    print("Person registered successfully!")


# عرض بيانات الأشخاص
def view_person(people):
    print("\n--- All Person ---")
    if not people:
        print("No person registered yet.")
        return

    for i, person in enumerate(people, start=1):
        print(
            f"{i}. ID: {person['id']} | "
            f"Name: {person['name']} | "
            f"Age: {person['age']} | "
            f"Reason: {person['reason']}")


# البحث عن شخص بالـ ID فقط
def search_person(people):
    print("\n--- Search Person ---")
    pid = input("Enter ID to search: ").strip()
    if not pid:
        print("ID cannot be empty.")
        return

    person = find_person(people, pid)
    if person is None:
        print("Person not found.")
    else:
        print(
            f"ID: {person['id']} | "
            f"Name: {person['name']} | "
            f"Age: {person['age']} | "
            f"Reason: {person['reason']}")


# حساب المبلغ والخصم لكبار السن
def calculate_bill(people):
    print("\n--- Calculate Bill ---")
    pid = input("Enter ID: ").strip()
    if not pid:
        print("ID cannot be empty.")
        return

    person = find_person(people, pid)
    if person is None:
        print("Person not found.")
        return

    print("\nClinics:")
    for clinic_no, info in clinic_services.items():
        print(f"Clinic {clinic_no}: {info['service']} ({info['fee']:.2f})")

    while True:
        clinic_no = input("Choose clinic number: ").strip()
        if clinic_no in clinic_services:
            selected_service = clinic_services[clinic_no]["service"]
            consultation_fee = clinic_services[clinic_no]["fee"]
            break
        print("Choose a valid clinic number.")

    discount = 0.0
    if person["age"] >= 60:
        discount = consultation_fee * 0.10

    total_amount = consultation_fee - discount

    print(f"Name: {person['name']} | Age: {person['age']} | Clinic: {clinic_no}")
    print(f"Selected service: {selected_service}")
    print(f"Consultation fee: {consultation_fee:.2f}")
    print(f"Discount (10%): {discount:.2f}")
    print(f"Total amount: {total_amount:.2f}")


# تشغيل الكود وعرض خيارات البدء
def main():
    people = []

    while True:
        print("\n=== Hospital Management System ===")
        print("1. Register person")
        print("2. View person")
        print("3. Search person")
        print("4. Calculate bill")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            register_patient(people)
        elif choice == "2":
            view_person(people)
        elif choice == "3":
            search_person(people)
        elif choice == "4":
            calculate_bill(people)
        elif choice == "5":
            print("Exiting system. Goodbye!")
            break
        else:
            print("Invalid option. Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
