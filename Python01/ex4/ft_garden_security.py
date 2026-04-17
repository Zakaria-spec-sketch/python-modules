class SecurePlant():
    def __init__(self, myname: str) -> None:
        self.name = myname
        self.__age = 0
        self.__height = 0

    def set_age(self, myage: int) -> None:
        if (myage < 0):
            print(
                "Invalid operation attempted: age ",
                myage,
                " days [REJECTED]"
            )

            print("Security: Negative age rejected")
        else:
            self.__age = myage
            print("Age updated:", self.__age, "days [OK]")

    def set_height(self, myheight: int) -> None:
        if (myheight < 0):
            print(
                f"\nInvalid operation attempted: height {myheight}cm "
                f"[REJECTED]"
            )

            print("Security: Negative height rejected\n")
        else:
            self.__height = myheight
            print("Height updated:", str(self.__height) + "cm [OK]")

    def get_height(self) -> int:
        return (self.__height)

    def get_age(self) -> int:
        return (self.__age)


if __name__ == "__main__":
    print("=== Garden Security System ===")
    p1 = SecurePlant("Rose")
    print("Plant created:", p1.name)
    p1.set_height(25)
    p1.set_age(30)
    p1.set_height(-5)
    print(
        "Current plant:",
        p1.name,
        "(" + str(p1.get_height()) + "cm,",
        str(p1.get_age()) + " days)"
    )
