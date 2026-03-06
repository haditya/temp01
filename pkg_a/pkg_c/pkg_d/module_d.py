class ClassD:
    """
    Class D
    """

    def __init__(self, value: int):
        """
        Ctor for ClassD

        :param int value: value for object of ClassD
        """
        self.name = "ClassD"
        self.value = value

    def method_d(self):
        return f"{self.name} method_d called with value {self.value}"
