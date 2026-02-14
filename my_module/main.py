import sys
from pathlib import Path

# Добавляем родительскую директорию в path
sys.path.insert(0, str(Path(__file__).parent.parent))

from my_module import Group, Student, GroupFullException


def main():
    st1 = Student("Male", 30, "Steve", "Jobs", "AN142")
    st2 = Student("Female", 25, "Liza1", "Taylor1", "AN145")
    st3 = Student("Female", 25, "Liza2", "Taylor2", "AN145")
    st4 = Student("Female", 25, "Liza3", "Taylor3", "AN145")
    st5 = Student("Female", 25, "Liza4", "Taylor4", "AN145")
    st6 = Student("Female", 25, "Liza5", "Taylor5", "AN145")
    st7 = Student("Female", 25, "Liza6", "Taylor6", "AN145")
    st8 = Student("Female", 25, "Liza7", "Taylor7", "AN145")
    st9 = Student("Female", 25, "Liza8", "Taylor8", "AN145")
    st10 = Student("Female", 25, "Liza9", "Taylor9", "AN145")
    st11 = Student("Female", 25, "Liza10", "Taylor10", "AN145")

    gr = Group("PD1")

    try:
        gr.add_student(st1)
        gr.add_student(st2)
        gr.add_student(st3)
        gr.add_student(st4)
        gr.add_student(st5)
        gr.add_student(st6)
        gr.add_student(st7)
        gr.add_student(st8)
        gr.add_student(st9)
        gr.add_student(st10)
        gr.add_student(st11)

    except GroupFullException as error:
        print(error)
    except Exception as error:
        print(error)


if __name__ == "__main__":
    main()
