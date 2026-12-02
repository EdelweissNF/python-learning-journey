#Python — Learning Tracker: While Loop, List, Dictionary & append()

#initial code
target = 5
completed = 0

while completed < target:
    print("Tugas selesai:", completed)

    answer = input()

    if answer == "ya":
        completed = completed + 1

    elif answer == "tidak":
        print("Lanjutkan nanti!")

print("Target tercapai!")

#<======== Trial before the fix (user) ========>

target = 5
completed = 0

while completed < target:
    print("Tugas selesai:", completed)

    answer = input()
    what = input()

    if answer == "ya":
        completed = completed + 1

    elif answer == "tidak":
        print("Lanjutkan nanti!")

    else:
        print("Jawab ya atau tidak untuk update lessons")

    for list in what:
        name_lessons = what[0]

    if what == "Mathematics":
        math = name_lessons

    elif what == "English":
        english = name_lessons

print("Target tercapai!")

#<======== Revision Version (AI) ========>

target = 5
completed = 0
lessons = []

while completed < target:
    print("Lessons completed:", completed)

    answer = input("Did you complete a lesson? ").lower()

    if answer == "ya":
        subject = input("Subject: ")
        name_lesson = input("Lesson name: ")

        lesson = {
            "subject": subject,
            "name": name_lesson
        }

        lessons.append(lesson)
        completed = completed + 1

        print("Lesson saved!")

    elif answer == "tidak":
        print("Lanjutkan nanti!")

    else:
        print("Please answer ya atau tidak.")

print("\nTarget tercapai!")
print("\n===== LEARNING HISTORY =====")

for lesson in lessons:
    print("Subject:", lesson["subject"])
    print("Lesson:", lesson["name"])
    print("--------------------")
