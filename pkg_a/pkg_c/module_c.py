from .pkg_d.module_d import ClassD


class ClassC:
    def __init__(self):
        print("ClassC initialized")

    def method_c(self):
        print("Method C called")
        d = ClassD(3)
        print(d.method_d())
